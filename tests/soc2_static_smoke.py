"""Exercise the emitted Pages artifact with a static server and real browsers."""
import argparse
from contextlib import contextmanager, nullcontext
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
from statistics import median
from threading import Thread
from time import perf_counter
from urllib.parse import urlsplit
from uuid import uuid4

from playwright.sync_api import expect, sync_playwright

from app import soc2_service as service
from app.fantasy_meta import VERSION
from tests.soc2_browser_smoke import browser_document, start_lifepath
from tests.soc2_persistence_smoke import button, heading
from tests.soc2_retirement_layout import enter_retirement, exercise_retirement_layout, open_benefit, retirement_fixtures
from tests.soc2_worker_paths import exercise_paths

expect.set_options(timeout=20000)


class StaticHandler(SimpleHTTPRequestHandler):
    def log_message(self, _format, *_args):
        pass

    def end_headers(self):
        if "/runtime/" in self.path or "static/" in self.path:
            self.send_header("Cache-Control", "public, max-age=600")
        super().end_headers()


@contextmanager
def serve_static(directory):
    handler = partial(StaticHandler, directory=directory)
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join()


def loaded(response):
    # Firefox exposes conditional navigation responses even when the cached page
    # loads successfully. The caller still verifies the displayed content.
    assert response and (response.ok or response.status == 304), (
        (response.status, response.url) if response else "No navigation response"
    )


def send(page, operation, body):
    value = page.evaluate(
        """async ([operation, serialized]) =>
          JSON.stringify(await fantasyRules.request(operation, JSON.parse(serialized)))""",
        [operation, json.dumps(body)],
    )
    return json.loads(value)


def verify_history(page):
    for profile in ("barbarian-1", "human-2", "human-3", "human-4", "human-5", "human-6"):
        previous = service.process("characters", {"name": "Prior release"}, version=profile)["save"]
        resumed = send(page, "resume", previous)["save"]
        assert previous == resumed
        imported = send(page, "import", previous)["save"]
        assert imported == {**previous, "id": imported["id"]}
    legacy = service.process("characters", {"name": "Original Barbarian"}, version="barbarian-1")["save"]
    legacy = {**legacy, "schema_version": 1, "origin_name": None}
    migrated = send(page, "import", legacy)["save"]
    assert migrated["schema_version"] == 2 and migrated["data_version"] == "barbarian-1"
    invalid = {**legacy, "ruleset": "traveller"}
    error = page.evaluate("save => fantasyRules.request('import', save).catch(error => error.status)", invalid)
    assert error == 422
    oversized = page.evaluate("""() => fantasyRules.request('import', {name: 'x'.repeat(1024 * 1024)})
        .catch(error => error.status)""")
    assert oversized == 413


def verify_failures(page, origin):
    context = page.context
    previous = browser_document(page)
    key = previous["id"]
    confirm = button(page, "Confirm characteristics")
    # Simulate the worker exiting before delivering a reply to the UI.
    page.evaluate("""() => {
      window.workerSend = Worker.prototype.postMessage;
      Worker.prototype.postMessage = function () {
        this.terminate();
        this.dispatchEvent(new Event('error'));
      };
    }""")
    confirm.click()
    expect(page.locator("#notice")).to_contain_text("saved progress was kept")
    assert browser_document(page, key) == previous
    page.evaluate("() => { Worker.prototype.postMessage = window.workerSend; }")
    page.evaluate("() => fantasyRules.connect()")

    # Exercise the same request timeout without a 30-second test delay.
    page.evaluate("""() => {
      document.getElementById('notice').textContent = '';
      window.originalTimeout = window.setTimeout;
      window.setTimeout = (callback, milliseconds, ...args) =>
        window.originalTimeout(callback, milliseconds === 30000 ? 20 : milliseconds, ...args);
      Worker.prototype.postMessage = () => {};
    }""")
    confirm.click()
    expect(page.locator("#notice")).to_contain_text("saved progress was kept")
    assert browser_document(page, key) == previous
    page.evaluate("""() => {
      window.setTimeout = window.originalTimeout;
      Worker.prototype.postMessage = window.workerSend;
    }""")
    page.evaluate("() => fantasyRules.connect()")

    page.evaluate("""() => {
      window.originalPut = IDBObjectStore.prototype.put;
      IDBObjectStore.prototype.put = function () { throw new DOMException("Full", "QuotaExceededError"); };
    }""")
    confirm.click()
    expect(page.locator("#notice")).to_contain_text("Browser storage is full")
    assert browser_document(page, key) == previous
    page.evaluate("() => { IDBObjectStore.prototype.put = window.originalPut; }")
    confirm.click()
    heading(page, "Choose a background")
    committed = browser_document(page, key)
    assert committed["revision"] == previous["revision"] + 1

    other = context.new_page()
    loaded(other.goto(origin))
    heading(other, "Choose a background")
    command = {"revision": committed["revision"], "action_id": str(uuid4()),
               "action": {"kind": "rename", "value": "Local Warden"}}
    before = {"save": committed, "command": command}
    assert send(page, "actions", before) == send(other, "actions", before)
    outcomes = page.evaluate("""async ({key, revision}) => (await Promise.allSettled(
      ["Warden A", "Warden B"].map(value => applyBrowserCommand(key, {
        revision, action_id: actionId(), action: {kind: "rename", value},
      }))
    )).map(result => result.status)""", {"key": key, "revision": committed["revision"]})
    assert sorted(outcomes) == ["fulfilled", "rejected"]
    expect(other.locator("#notice")).to_contain_text("changed in another tab")
    assert browser_document(other, key)["revision"] == committed["revision"] + 1
    other.close()
    page.reload()
    page.evaluate("() => fantasyRules.connect()")
    heading(page, "Choose a background")
    backup = browser_document(page, key)
    with page.expect_download() as download:
        button(page, "Export JSON").click()
    assert json.loads(download.value.path().read_text()) == backup
    page.locator("#import-character").set_input_files(
        {"name": "backup.json", "mimeType": "application/json", "buffer": json.dumps(backup).encode()}
    )
    page.wait_for_function("id => document.getElementById('saved-character').value !== id", arg=key)
    imported = browser_document(page)
    assert imported["id"] != key and imported == {**backup, "id": imported["id"]}


def exercise(browser, origin, viewport, screenshots, *, hosted=False):
    app = origin + "/fantasy-lifepath/"
    context = browser.new_context(viewport=viewport, accept_downloads=True)
    page = context.new_page()
    external = []
    errors = []
    requests = []
    runtime_types = {}
    context.on("request", lambda request: requests.append((request.method, request.url)))
    def record_runtime(response):
        url = urlsplit(response.url)
        if "/runtime/" in url.path and response.ok:
            runtime_types[Path(url.path).suffix] = response.headers.get("content-type", "").split(";")[0]

    context.on("response", record_runtime)
    context.route("**/*", lambda route: route.continue_() if route.request.url.startswith(origin + "/")
                  else (external.append(route.request.url), route.abort()))
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("console", lambda message: errors.append(message.text)
            if "Content Security Policy" in message.text else None)

    start = perf_counter()
    loaded(page.goto(app))
    page.evaluate("() => fantasyRules.connect()")
    cold = (perf_counter() - start) * 1000
    expect(page).to_have_title("Fantasy Lifepath · Sword of Cepheus 2e Character Creator")
    expect(page.get_by_role("link", name=f"About v{VERSION}")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    if viewport["width"] > 800:
        metrics = exercise_paths(lambda operation, body: send(page, operation, body))
        verify_history(page)
        # A timer scheduled by the UI executes while a replay is queued in the worker.
        assert page.evaluate("""async () => {
          const save = (await fantasyRules.request('characters', {name: 'Timer'})).save;
          const work = fantasyRules.request('resume', save).then(() => 'worker');
          const timer = new Promise(resolve => queueMicrotask(() => resolve('ui')));
          return await Promise.race([work, timer]) === 'ui';
        }""")
    else:
        metrics = {}
    context.unroute_all()  # Playwright routing disables the browser HTTP cache.
    page.reload()
    page.evaluate("() => fantasyRules.connect()")
    start = perf_counter()
    page.reload()
    page.evaluate("() => fantasyRules.connect()")
    warm = (perf_counter() - start) * 1000

    if viewport["width"] > 800:
        # Block the runtime on a fresh page, then resume normally on retry.
        broken = context.new_page()
        broken.add_init_script("""(() => {
          const NativeWorker = globalThis.Worker;
          let first = true;
          globalThis.Worker = class extends NativeWorker {
            constructor(url, options) {
              super(first ? new URL('missing-worker.js', location.href) : url, options);
              first = false;
            }
          };
        })();""")
        loaded(broken.goto(app))
        expect(broken.locator("#notice")).to_contain_text("saved progress was kept")
        broken.evaluate("() => fantasyRules.connect()")
        broken.close()
    page.get_by_label("Name", exact=True).fill("<b>Forest Warden</b>")
    start_lifepath(page)
    heading(page, "Assign characteristics")
    expect(page.locator("#summary h3").first).to_have_text("<b>Forest Warden</b>")
    expect(page.locator("#summary h3 b")).to_have_count(0)
    if screenshots:
        screenshots.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=screenshots / f"characteristics-{viewport['width']}.png", animations="disabled")
    verify_failures(page, app)
    for route, phrase in (("settings/", "Character Generation Settings"), ("about/", f"Fantasy Lifepath v{VERSION} is an unofficial"),
                          ("notices/software.txt", "Copyright (c) 2026 avorial"),
                          ("notices/rules.txt", "Rules content and software notices"),
                          ("help/", "Character generation and validation run on this device."),
                          ("notices/ogl.txt", "Stellagama"), ("notices/runtime.txt", "Pyodide"),
                          ("notices/browser/compiled-runtime-notices.txt", "Expat 2.7.3"),
                          ("notices/browser/pydantic-core-rust-notices.txt", "pyo3 0.26.0")):
        loaded(page.goto(app + route))
        expect(page.locator("body")).to_contain_text(phrase)
        if route == "about/":
            expect(page.get_by_role("link", name="Report a bug or rules discrepancy")).to_have_attribute(
                "href", "https://github.com/taikkuus/fantasy-lifepath/issues/new/choose"
            )
        loaded(page.reload())
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert runtime_types.get(".wasm") == "application/wasm", runtime_types
    assert runtime_types.get(".mjs") in {"text/javascript", "application/javascript"}, runtime_types
    missing = page.goto(app + ("missing-lifepath-test/" if hosted else "404.html"))
    assert missing and missing.status == (404 if hosted else 200)
    expect(page.get_by_role("heading", name="Page not found")).to_be_visible()
    assert not errors and not external, (errors, external)
    assert all(method == "GET" and url.startswith(origin + "/") and "/api/" not in url
               for method, url in requests), requests
    print(json.dumps({"browser": browser.browser_type.name, "version": browser.version, "width": viewport["width"],
                      "cold_ms": round(cold, 1), "cached_ms": round(warm, 1),
                      "operations_ms_median": {key: round(median(values), 1) for key, values in metrics.items()}}),
          flush=True)
    context.close()


def verify_upgrade(browser, app, previous_site):
    """Serve the previous release on the target origin until it creates a local save."""
    with browser.new_context(viewport={"width": 390, "height": 844}) as context:
        def serve_previous(route):
            relative = urlsplit(route.request.url).path.removeprefix("/fantasy-lifepath/")
            path = previous_site / "fantasy-lifepath" / relative
            route.fulfill(path=path / "index.html" if path.is_dir() else path)

        context.route(app + "**", serve_previous)
        page = context.new_page()
        loaded(page.goto(app))
        page.evaluate("() => fantasyRules.connect()")
        old_version = page.get_by_role("link", name="About v", exact=False).inner_text()
        assert old_version != f"About v{VERSION}"
        rogue, _, _ = retirement_fixtures()
        enter_retirement(page, rogue)
        previous = browser_document(page)

        context.unroute_all()
        loaded(page.reload())
        page.evaluate("() => fantasyRules.connect()")
        expect(page.get_by_role("link", name=f"About v{VERSION}")).to_be_visible()
        heading(page, "Spend retirement benefits")
        assert browser_document(page) == previous
        page.get_by_role("group", name="Retirement benefit pools").get_by_role("button", name="Rogue").click()
        open_benefit(page, "material")
        print(f"{browser.browser_type.name}: {old_version.removeprefix('About ')} save resumed unchanged on v{VERSION}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    target = parser.add_mutually_exclusive_group(required=True)
    target.add_argument("--site", type=Path)
    target.add_argument("--url", help="Hosted HTTPS project URL ending in /fantasy-lifepath/")
    parser.add_argument("--browser", choices=("chromium", "firefox", "both"), default="both")
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--previous-site", type=Path, help="Previous static build for a same-origin save upgrade test")
    args = parser.parse_args()
    if args.url:
        url = urlsplit(args.url)
        if (url.scheme != "https" or not url.hostname or url.username or url.password
                or url.path != "/fantasy-lifepath/" or url.query or url.fragment):
            parser.error("--url must be an HTTPS origin with the /fantasy-lifepath/ project path")
        server = nullcontext(f"https://{url.netloc}")
    else:
        server = serve_static(args.site)
    with server as origin, sync_playwright() as playwright:
        for name in ("chromium", "firefox") if args.browser == "both" else (args.browser,):
            executable = os.environ.get("CHROMIUM_PATH") if name == "chromium" else None
            with getattr(playwright, name).launch(executable_path=executable) as browser:
                for width, height in ((1280, 900), (390, 844)):
                    exercise(browser, origin, {"width": width, "height": height},
                             args.screenshots if name == "chromium" else None, hosted=bool(args.url))
                exercise_retirement_layout(browser, f"{origin}/fantasy-lifepath/",
                                           args.screenshots if name == "chromium" else None)
                if args.previous_site:
                    verify_upgrade(browser, f"{origin}/fantasy-lifepath/", args.previous_site)


if __name__ == "__main__":
    main()

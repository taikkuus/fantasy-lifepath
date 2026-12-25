"""Exercise the built Pages entry point without letting any request reach the network."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

from scripts.build_fantasy import ROOT, build
from app import soc2_service
from app.soc2_worker import action_die
from tests.soc2_worker_paths import Lifepath, benefits, normalized, terms

ORIGIN = "https://taikkuus.github.io"
BASE = "/fantasy-lifepath/"
APP = ORIGIN + BASE
COUNT = "https://synthetic-test.goatcounter.com/count?"


def ready_to_finish():
    def native(operation, body):
        return normalized(soc2_service.process(operation, body, dice_for=action_die))

    path = Lifepath(native, {}, "human", generation="points")
    path.act("assign", scores=[4, 5, 6, 8, 9, 10])
    path.act("background", value=path.view["actions"]["background"][0])
    path.act("enter", value="Barbarian")
    path.act("service", value="Melee")
    terms(path)
    benefits(path)
    path.act("trait", value=next(t for t in path.view["actions"]["trait"] if t != "Spell"))
    return json.dumps(path.save).encode()


def exercise(browser, site):
    page = browser.new_page(viewport={"width": 390, "height": 844}, service_workers="block")
    page.add_init_script("Object.defineProperty(navigator, 'webdriver', {value: false})")
    hits = []
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))

    def intercept(route):
        request = route.request
        url = urlsplit(request.url)
        if url.hostname.endswith(".goatcounter.com"):
            hits.append((request.url, request.method, request.post_data,
                         request.headers.get("referer"), request.headers.get("cookie")))
            return route.abort()
        if request.resource_type == "document":
            file = site / ("help/index.html" if url.path == BASE + "help/" else "index.html")
        else:
            file = site / url.path.removeprefix(BASE)
        return route.fulfill(path=file) if file.is_file() else route.abort()

    page.route("**/*", intercept)
    for url in ("http://localhost:3000" + BASE, "https://preview.invalid" + BASE,
                APP + "branch/", ORIGIN + "/fantasy-lifepath-copy/"):
        page.goto(url)
    assert not hits
    page.goto(APP + "?private=test#secret", referer="https://example.invalid/private")
    page.wait_for_selector("#import-character:enabled")
    page.locator("#import-character").set_input_files({
        "name": "synthetic.json", "mimeType": "application/json", "buffer": ready_to_finish(),
    })
    page.wait_for_selector("#import-character:enabled")
    assert page.locator("#export-character").is_enabled(), page.locator("#notice").inner_text()
    with page.expect_download():
        page.locator("#export-character").click()
    page.get_by_role("button", name="Finish character", exact=True).click()
    page.get_by_role("heading", name="Character complete", exact=True).wait_for()
    page.evaluate("""() => {
        render();
        render();
        document.dispatchEvent(new Event('soc2-unknown'));
    }""")
    with page.expect_event("requestfailed", lambda req: "help-viewed" in req.url):
        page.get_by_role("link", name="Help", exact=True).click()
    page.wait_for_load_state()
    expected = [(COUNT + query, "GET", None, None, None) for query in (
        "p=/fantasy-lifepath/", "p=character-exported&e=1",
        "p=character-completed&e=1", "p=help-viewed&e=1")]
    assert hits == expected, hits
    page.goto(APP)
    page.get_by_role("button", name="Analytics & privacy").click()
    page.locator("#skip-analytics").check()
    page.evaluate("document.dispatchEvent(new Event('soc2-exported'))")
    page.reload()
    page.goto(APP + "help/")
    assert page.locator("#skip-analytics").is_checked()
    page.locator("#skip-analytics").uncheck()
    page.add_init_script("if (location.hash === '#offline') Object.defineProperty(navigator, 'onLine', {value:false, configurable:true})")
    page.goto(APP + "#offline")
    page.evaluate("""() => {
        document.dispatchEvent(new Event('soc2-exported'));
        delete navigator.onLine;
        dispatchEvent(new Event('online'));
    }""")
    page.add_init_script("Object.defineProperty(navigator, 'globalPrivacyControl', {value:true})")
    page.goto(APP + "?gpc")
    assert hits == expected + expected[:1], hits
    assert not errors, errors
    page.close()


if __name__ == "__main__":
    with TemporaryDirectory() as temp, sync_playwright() as pw:
        for code in ("", "-", "bad.example/path", "synthetic-test"):
            with patch.dict(os.environ, GOATCOUNTER_CODE=code):
                site = build(Path(temp), BASE, ROOT / ".cache/pyodide")
            if code != "synthetic-test":
                assert "goatcounter.com" not in (site / "index.html").read_text()
        for engine in (pw.chromium, pw.firefox):
            with engine.launch() as browser:
                exercise(browser, site)
                print(engine.name, "passed")

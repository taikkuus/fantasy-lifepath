# Maintaining Fantasy Lifepath

This guide follows the standalone 1.0.0 application on [main at 8c420d7](https://github.com/taikkuus/fantasy-lifepath/commit/8c420d7). Think of each open tab as a client with its own Python service. Tabs on the same origin share a transactional character store. GitHub Pages only serves files.

## First hour

1. [Build and open the site](#run-the-shipping-application). Create a character, reload, export, then import. Watch Network during startup and again during a roll. Only startup needs runtime downloads.
2. Read [process, checked_save and advance_save](../app/soc2_service.py) alongside [selections and advance](../app/engine/soc2.py). Start with a single branch of the state machine.
3. Follow [submit and useCharacter](../app/static/js/soc2.js) through [applyBrowserCommand and changeBrowserSave](../app/static/js/soc2-storage.js). The database commit separates a proposed outcome from progress the player can resume.
4. Read one [worker parity path](../tests/soc2_worker_paths.py) and the [browser execution decision](BROWSER_EXECUTION.md) before changing a boundary.

## Run the shipping application

From the repository root on Linux or macOS, using Python 3.12 and a fresh output directory as in CI, run

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip==26.3.1
python -m pip install -r requirements-fantasy-dev.txt
python -m pytest -q tests/test_soc2*.py
python -m playwright install chromium firefox
python scripts/build_fantasy.py
python scripts/verify_fantasy_artifact.py dist/site/fantasy-lifepath
python -m tests.soc2_static_smoke --site dist/site
python -m http.server 2027 --bind 127.0.0.1 --directory dist/site
```

Open [the project path](http://127.0.0.1:2027/fantasy-lifepath/). The smoke test starts its own server and exits. The last command keeps a server open for manual work. See [Development](DEVELOPMENT.md) for PowerShell, Linux system libraries and local Chromium. There is no live reload. Rebuild after editing sources. If the asset stamp changed, use a fresh output root, e.g. add `--output dist/check` and substitute `dist/check` for `dist/site` throughout. The builder leaves previous runtime directories in place and verification requires exactly one.

## What executes where

```text
Build machine                     Pages                  Browser
Jinja + catalog() --------------> HTML ----------------> DOM + event handlers
allowlisted assets -------------> CSS, JS -------------> main thread
Python modules + JSON ----------> engine.zip --+
locked runtime + wheels --------> Wasm, etc. --+-------> dedicated worker
                                                         Python process()
Main thread  -- operation + JSON body --> worker
             <-- save + presentation ----
             --> IndexedDB transaction --> render
```

[build_fantasy.py](../scripts/build_fantasy.py) is the packager. Jinja renders [soc2.html](../app/templates/soc2.html) with the reference catalog once at build time. The browser receives HTML and ordinary JS files, without an npm install, transpiler or JS bundle. The Python bundle is a ZIP. New modules, catalogs and assets need entries in `ENGINE_FILES` or `ASSET_FILES`. A native import can therefore pass while the deployed import fails.

`TEMPLATES` produces real index pages for the creator, settings, about and help, plus a 404 page. `route` and `asset` include the configured base. Opening an HTML file directly or serving the inner folder at localhost root breaks those URLs. Character phases change in memory without URL navigation. There is no service worker or guaranteed offline install. The dedicated worker computes rules and cannot intercept navigation.

The builder hashes the engine archive, runtime manifest and assets into a 12-character stamp. The worker client copies its script's `?v=` to the worker URL. [soc2-worker.js](../app/static/js/soc2-worker.js) uses that value to locate `runtime/<stamp>/`, loads Pyodide (CPython compiled to WebAssembly), loads Pydantic, unpacks the engine into the virtual filesystem at `/fantasy` and obtains Python's `dispatch`. Ordinary Python file reads still find the JSON tables.

**Why this cost?** The [decision record](BROWSER_EXECUTION.md) compares maintaining a second rules implementation, operating a server and reusing Python in a worker. Keeping replay behavior and character data local was worth a larger download and startup delay. Its measured cold boot transferred about 15.8 MB uncompressed. A cached download can still require interpreter initialization.

## Trace 1 — confirm a species and start a character

1. At the bottom of [soc2.js](../app/static/js/soc2.js), the first render builds the setup screen. Startup reads the IndexedDB summaries, connects the worker and resumes the active ID if present. `characterSpeciesSelection` intercepts form submission with `preventDefault()` so the browser stays on the page. The payload combines the name, [saved generation settings](../app/static/js/soc2-settings.js) and selected species. Settings become part of this character's initial conditions.
2. `api("/local/characters", …)` looks like HTTP. In the static build it strips the prefix and calls [fantasyRules.request](../app/static/js/soc2-worker-client.js). The client serializes the body, awaits readiness and posts a message. Its sequence number matches a response to a Promise, the JS equivalent of a future. This number has no journal meaning.
3. The main thread processes input and updates the DOM, the browser's tree of live elements. Awaiting a pending Promise yields control so the event loop can process other work. Python runs on a separate thread. `perform` guards against repeated submissions while waiting and restores controls in `finally`. It cannot lock another tab.
4. [dispatch](../app/soc2_worker.py) decodes JSON and calls `soc2_service.process("characters", body, …)`. Pydantic validates `Create`. `start_save` selects the species profile when species is explicit, calls `engine.begin` and creates a UUID, revision zero and empty journal. Omitting species takes the default human profile path, an important distinction for tests.
5. The reply contains `save` and `presentation`. `view` supplies legal actions, derived values and [scene_view](../app/engine/soc2_presentation.py). `keepBrowserPacket` validates the packet and commits a save plus library summary. `useCharacter` adopts the combined view, updates the active pointer and renders.
6. These “components” are functions. `render` clears controls with `replaceChildren`, then refreshes the summary, log, scene and phase controls. Detached inputs lose their listeners and unsaved values. Keep selections that must survive a redraw in a draft and restore focus after transitions. [soc2-details.js](../app/static/js/soc2-details.js) manages detail UI and [soc2-library.js](../app/static/js/soc2-library.js) builds management controls. Check template script order when changing shared globals.

## Trace 2 — a career event that pauses for input

In [engine/soc2.py](../app/engine/soc2.py), follow `career_restrictions`, `eligible_careers` and `selections` before reading the picker. The UI can preview eligibility, but `advance` validates the phase and permitted value again. Training can consume a pick via `finish_training_pick` or leave it available after a capped rolled result.

* **Send.** From the event controls, `submit` wraps the action in a command with the current revision and a Web Crypto UUID. `applyBrowserCommand` rereads the save and sends `{save, command}` to `actions`. The worker has no authoritative session object.
* **Validate and roll.** `checked_save` reconstructs the history before `advance_save` applies a new command. Its recording die wraps [action_die](../app/soc2_worker.py), seeded from save ID, revision and action ID. An identical in-memory retry reuses the command. Once committed, replay reads the recorded faces directly.
* **Pause.** The interactive `event` branch opens a scene, calls `table_roll` against the current career's event table and calls `settle`. Inspect `state.queue`, `state.pending` and `state.scene` together. A choice suspends work. A separate `resolve` command must match the pending choice ID, enqueues the chosen effects, clears the pending choice and settles again. A requested roll uses `roll_step` and `resolve_effects(trigger_roll=True)`. Specialized effects can enter [soc2_mishaps.py](../app/engine/soc2_mishaps.py).
* **Progress.** Follow `acknowledge` and `finish_term` for consequences and aging. When available, `continue`, `switch` and `retire` enter `start_term`, `start_switch` and `start_retirement`. Check `ledger` and career balances when debugging a benefit spend. A single event can span several saved revisions.
* **Commit.** Each accepted new command advances the revision once and appends a receipt containing the command and dice. The engine mutates its working state. On failure discard that candidate. On success the UI verifies the prior journal prefix and new receipt before writing and rendering.

## Saves are a compatibility contract

Three versions matter independently.

| Boundary | Meaning | Maintenance consequence |
| --- | --- | --- |
| IndexedDB `soc2-character-saves` version 1 | Local database structure. Store `characters` contains `{id, save, summary}`. Store `migrated` tracks legacy copies. | Change store structure through `openBrowserDatabase` and its upgrade handler. The in-memory `saveIndex` is disposable. |
| `Save.schema_version` | JSON document format for ruleset `sword-of-cepheus-2e`. | `migrate` validates v1 first, records the original name and legacy revision, then restores pending scene context with `upgrade_state`. Replay switches to interactive behavior at the boundary. |
| `Save.data_version` | Semantics of the rules used for this history, including older human profiles. | Keep old tables and interpretation available. A JSON document can parse perfectly and still fail replay after a rule edit. |

`validate_save` requires revision to equal journal length. `replay` starts with original identity details, options and profile, checks sequential revisions and unique IDs, consumes exactly the saved dice, then validation compares reconstructed and stored state. The narrative log is for display. The journal drives reconstruction. This detects inconsistencies without proving the origin of a file. Validation cost grows with history and `view` sometimes replays again for presentation. Limits in [soc2_service.py](../app/soc2_service.py) include 512 actions, 64 faces per receipt, a 1 MiB request and 8 KiB reserved from that for command overhead.

**Two tabs.** An identical command already in the journal returns the historical result through that receipt. Reusing its ID with a different body or submitting a new command at a stale revision gives 409. Separately, `changeBrowserSave` rereads the row inside a read/write transaction and compares revision and last action ID. Only transaction completion resolves the write. This closes the race while the worker was busy. BroadcastChannel messages refresh other tabs when supported. On a 409, inspect the reloaded state before retrying.

**Backup and restore.** Use Manage characters → Export JSON for each character before clearing site data or changing hosts. `downloadCharacter` synchronizes spell and trait drafts, reads the stored save and creates a downloadable Blob. Import parses the file locally and validates it via `process("import", …)`, assigning a new ID. Resume retains the ID. Test a restore by comparing the phase, pending choice and history, then advancing the copy. Traveller documents are rejected.

IndexedDB and localStorage are scoped by scheme, host and port. Paths on the same origin share storage. Even localhost and 127.0.0.1 have different libraries. localStorage holds the active pointer, settings and some drafts. sessionStorage keeps tab-specific setup and assignment drafts. If characters appear missing, check origin, browser profile and the IndexedDB rows in DevTools before resetting anything. A lost pointer can leave intact characters under Resume. For quota errors export first. There is no hosted recovery database.

## Dependencies and upgrade boundaries

The browser execution ADR documents the architecture choice. The explanations below describe what each dependency buys the current code, without assuming historical package selection motives.

| Installation boundary | Responsibility and upgrade risk |
| --- | --- |
| [requirements-fantasy.txt](../requirements-fantasy.txt) | pip installs exact native versions, including supporting packages. Pydantic 2.14.4 and pydantic-core 2.50.5 enforce Python models for actions, state, saves and typed table effects. Compare serialized defaults and validation errors when upgrading. Keep Docker and its smoke test aligned. |
| Jinja2 and MarkupSafe in that file | Share autoescaped HTML templates between static generation and [native pages](../app/soc2_pages.py). Check generated URLs, embedded catalog and escaping in both modes. |
| FastAPI, Starlette and Uvicorn | Native request routing, ASGI middleware/responses and server process. Supporting HTTP, CLI, async and typing libraries are pinned alongside them. They do not ship in the browser archive. |
| [licenses/pyodide-runtime.json](../licenses/pyodide-runtime.json) | Source URL, sizes and SHA-256 pins for Pyodide 314.0.8, its loader, standard library, Wasm, upstream pyodide-lock.json and five wheels. Python 3.14.2 uses Pydantic 2.12.5 with its Wasm-specific core 2.41.5. annotated-types, typing-extensions and typing-inspection support constraints and type analysis. Native wheels cannot replace this compiled core. |
| [requirements-fantasy-dev.txt](../requirements-fantasy-dev.txt) | Includes the runtime requirements plus pytest for native regressions, httpx for TestClient and Playwright for actual browser execution. Install matching browsers after a Playwright bump. Watch Starlette's TestClient deprecation warning about httpx when updating the HTTP stack. |
| [GitHub Actions](../.github/workflows/static-fantasy.yml) | SHA-pinned checkout and setup-python prepare runners. upload-pages-artifact packages the verified directory, deploy-pages publishes it and upload-artifact retains hosted test evidence. Review permissions and runner compatibility separately from pip pins. |

The requirements are version pins, not a hash lock of every development dependency. The browser manifest is a separate integrity boundary. `stage_runtime` fetches build inputs into `.cache/pyodide` and verifies them. Users fetch the packaged runtime from the site. For an upgrade check interpreter and Wasm ABI compatibility, update pinned files and [runtime notices](../licenses/BROWSER-RUNTIME.md), then run historical saves through native and both browser engines. Never fix a hash mismatch by accepting an unexplained download.

## Making a change

**Example — a new career event outcome.** Start in [rule decisions](RULE_DECISIONS.md) and [licensing review](LICENSING_REVIEW.md). Record the source and ambiguity before encoding anything. Follow the career's event table in [app/data/soc2](../app/data/soc2/) and the `Rules` model. Prefer composing existing effects. If a new operation is needed, update the effect types, validation, resolution and scene descriptions together. Check [reference loading](../app/engine/soc2_reference.py) for display metadata. Keep identifiers stable. If old receipts would now consume different dice or produce different state, introduce a profile and review `DataVersion`, `checked_save`, profile selection, catalog and JS version checks together.

Write a deterministic test with an injected die, save at a pending option, resume, resolve and retry. Assert the ledger and journal changed once. Include an old-profile fixture. Run the full native suite, then add a [worker path](../tests/soc2_worker_paths.py) if the change crosses the JSON boundary. Check the rendered decision even if replay passes.

**Example — a toolbar overflows on a phone.** Run

```sh
python -m tests.soc2_static_smoke --site dist/site --screenshots dist/screens
```

Use [retirement fixtures](../tests/soc2_retirement_layout.py) to reproduce the same phase. Inspect the offending element's bounding rectangle, compare scrollWidth with clientWidth up its parents and check computed grid/flex minimums in both browsers. Start with [soc2.css](../app/static/css/soc2.css) and check [shared styles](../app/static/css/style.css) for overrides. [2357630](https://github.com/taikkuus/fantasy-lifepath/commit/2357630) let a label shrink with `min-width: 0` and bounded its width. It also changed the test. Assert the control stays visible and usable after selection and redraw. Desktop viewport emulation still needs a real-device check for touch and keyboard behavior.

**If startup stalls**, inspect the worker console and Network for the stamped JS, Wasm, wheels and engine ZIP. A 404 returning HTML often means a base-path or mixed-release problem. The client resets pending requests after a 90-second startup timeout or a 30-second operation timeout. If startup succeeds but an action fails, inspect the operation and status at `api`. A 422 points to validation or an illegal transition, 413 to size limits. Reproduce with a synthetic fixture instead of posting a player's save.

## Verification and deployment

* Native coverage under [tests](../tests/) includes engine and acceptance paths, content checks, human and species rules, generation settings, journal behavior and browser API validation. `test_soc2_library.py` exercises legacy file operations. Browser storage requires the separate smoke run.
* [verify_fantasy_artifact.py](../scripts/verify_fantasy_artifact.py) checks exact inventory, archive contents, runtime and notices and prints a manifest digest. [soc2_static_smoke.py](../tests/soc2_static_smoke.py) exercises the built entry page, worker/native parity, reloads, import/export, competing tabs and retirement layouts. Use `--browser chromium` or `--browser firefox` to isolate failures. For migration and fallback suites see [Development](DEVELOPMENT.md).
* [static-fantasy.yml](../.github/workflows/static-fantasy.yml) verifies pull requests and pushes to main. Publishing requires manual dispatch with publish enabled, the expected repository, main and the reviewed full SHA matching the run. Only the inner project directory is uploaded. The deploy job uses the github-pages environment and Pages and OIDC write permissions.
* Hosted verification runs **after publication** against [the HTTPS site](https://taikkuus.github.io/fantasy-lifepath/). Supplying a previous revision adds a same-origin upgrade check. Inspect hosted-acceptance screenshots and logs. A failed hosted test does not automatically roll back. Follow [Deployment](DEPLOYMENT.md) and [Releasing](RELEASING.md) for operational steps.

## Where the fork ends

The [historical fork](https://github.com/taikkuus/sword-of-cepheus-character-generator) retained Traveller ancestry and a combined application. The browser path already existed at integration [9b768f2](https://github.com/taikkuus/sword-of-cepheus-character-generator/commit/9b768f2). The [standalone snapshot](https://github.com/taikkuus/fantasy-lifepath/commit/114dd0c) excluded Traveller entry points, publishing workflows and unrelated exports. Use [Source transition](SOURCE_TRANSITION.md) to trace earlier history.

For optional self-hosting stop the static server and run `python -m uvicorn app.fantasy:app --host 127.0.0.1 --port 2027 --no-access-log` at [the native route](http://127.0.0.1:2027/soc2). [Dockerfile.fantasy](../Dockerfile.fantasy) and [Compose](../compose.fantasy.yml) package this fallback. Without the worker client, `api` uses fetch against [the stateless HTTP adapter](../app/soc2_browser.py). Character bodies cross the network and dice use a keyed seed. IndexedDB remains the store. [tests/fantasy_dev.py](../tests/fantasy_dev.py) exposes historical file routes for migration tests. That separate copy operation uses `migrateLegacySaves` and the migrated marker. Pages cannot reach those private files.

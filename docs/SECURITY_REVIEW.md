# Fantasy Lifepath security review

Assessment date **December 14, 2026**. The candidate is `1.0.0-rc.2`, based on the accepted integration at `9b768f2f03edef0f60949596800ab09991d563c0`. The payload and browser data flow are verified locally. Hosted verification requires the independent repository and its Pages deployment.

## What ships

| Component | Pinned version and evidence |
| --- | --- |
| Pyodide loader, runtime JS and WebAssembly | Pyodide **314.0.8**, Emscripten **5.0.3**, wasm32 ABI **2026_0**. The generated site verifies every loader, WASM and package byte against the runtime lock. Pyodide’s browser loader uses native fetch and Web Worker facilities. Its Node-only dependencies are outside this path. |
| CPython and native libraries | **3.14.2**. Runtime inspection reported Expat **2.7.3**, SQLite **3.39.0**, mpdecimal **2.5.1**, zlib **1.3.1**, and Zstandard **1.5.7**. Matching build inputs specify bzip2 **1.0.6**, liblzma from XZ Utils **5.2.2**, plus pinned libffi and hiwire revisions. The runtime’s `_ssl` module reports a stub, and the compiled `_hashlib` module is absent. |
| Python wheels | Pydantic **2.12.5**, pydantic-core **2.41.5**, annotated-types **0.7.0**, typing-extensions **4.15.0**, typing-inspection **0.4.2**. The installed wheel hashes and lengths match the reviewed manifest. |
| Rust in pydantic-core | The wheel identifies Rust commit `8bab26f4f68e0e26f0bb7960be334d5b520ea452`, consistent with the upstream Rust **1.93.0** pin. Identifiable crate paths match the tagged Cargo lock. Notable parsed types and bridge crates include PyO3 **0.26.0**, serde_json **1.0.145**, url **2.5.4**, jiter **0.11.1**, regex **1.12.2** and idna **1.1.0**. |
| Build and verification only | CI uses native Python 3.12, pip **26.3.1**, Jinja2 **3.1.6**, native Pydantic **2.14.4** and pydantic-core **2.50.5**, Playwright **1.65.2**, and the packages in the development lock. The build inputs stay outside the site. |

Pyodide **314.0.8** is the latest stable version in the current 314 line. The available **315.0.0a3** is a prerelease with a different interpreter line. Replacing the pinned stable browser runtime with that prerelease would introduce a new compatibility surface. Retain the current stable pin and reassess when a supported successor updates the interpreter and wheels. [Pyodide releases](https://github.com/pyodide/pyodide/releases) · [Exact runtime files](../licenses/pyodide-runtime.json) · [Compiled components and source](../licenses/browser/compiled-runtime-notices.txt)

## Advisory disposition

| Advisory or category | Applicability to the static candidate |
| --- | --- |
| CPython JSON encoder safety and parser fixes | Later 3.14 releases fix a crash involving a private encoder call and an encoder use-after-free when an object changes during serialization. Incoming data reaches CPython’s JSON decoder. The app serializes plain decoded data and normalized model output, invokes the public JSON encoder without user callbacks, and runs each operation with a single interpreter. JSON handling remains a residual attack surface. |
| Expat, including CVE-2026-4224 and later fixes in Expat 2.11.0 | Expat 2.7.3 is present. Character content enters as JSON and never reaches XML, entity expansion or XML application callbacks. Upgrade through a supported Pyodide build. |
| CPython tar, ZIP and bz2, LZMA, gzip and Zstandard fixes | Some relevant modules are included. Import accepts capped JSON text. The worker extracts the same-origin, verified build archives, which contain trusted ZIP entries. It never extracts a player’s upload or decompresses player content. |
| CPython TLS, cookie and HTTP parsing fixes | The site uses browser HTTPS and fetch. Python’s SSL module in this distribution is a stub. The worker receives messages and handles character objects locally. It never operates an application HTTP server or TLS socket. |
| Older SQLite and native compression libraries | SQLite and the listed compression libraries are linked. The app has no SQLite schema or SQL action and takes no database input. IndexedDB is implemented by the browser. User JSON is separate from the trusted asset unpacking path. |
| PyO3 RUSTSEC-2026-0176 and RUSTSEC-2026-0177 | The bundled 0.26.0 is in scope upstream and 0.29.0 contains fixes. The reviewed pydantic-core source has no use of the affected list/tuple iterator `nth`/ `nth_back` methods or the affected closure constructor. The worker executes on one interpreter thread. Keep the advisories in view for future schema changes. |
| serde_json RUSTSEC-2026-0649, -0650 and -0659 | The lock uses 1.0.145. Fixes are in 1.0.156–1.0.157. The app’s external data travels through ordinary Python JSON and Pydantic field validation. The reviewed settings and save schemas use neither `RawValue` through a custom deserializer nor a Rust boolean-key map. |
| url RUSTSEC-2026-0592 | The included url 2.5.4 predates the fix in 2.5.9. The rules state has no URL fields or Rust origin calculation on user input. Browser URLs used for loading assets originate in fixed application paths. |
| Python wheels and build environment | The five browser wheel versions returned zero known PyPI advisories on December 14. The native environment originally used pip 25.0.1, which triggered multiple advisory rows. CI now installs pip 26.3.1 before dependencies. A repeat scan of that environment returned zero known Python package advisories. This scan does not cover compiled libraries. |
| GitHub Actions | Checkout, setup-python, upload-pages-artifact, deploy-pages and upload-artifact use exact commit SHAs. On December 14 the five upstream GitHub repository advisory listings returned no published entries. The branch workflow uses a read-only token and checks out with credentials disabled. The deployment job alone can write Pages and request OIDC. |

[CPython 3.14 release news](https://github.com/python/cpython/tree/v3.14.11/Misc/NEWS.d) · [PyO3 advisory 0176](https://rustsec.org/advisories/RUSTSEC-2026-0176.html) · [PyO3 advisory 0177](https://rustsec.org/advisories/RUSTSEC-2026-0177.html) · [serde_json advisory 0649](https://rustsec.org/advisories/RUSTSEC-2026-0649.html) · [serde_json advisory 0650](https://rustsec.org/advisories/RUSTSEC-2026-0650.html) · [serde_json advisory 0659](https://rustsec.org/advisories/RUSTSEC-2026-0659.html) · [url advisory 0592](https://rustsec.org/advisories/RUSTSEC-2026-0592.html)

## Static controls and remaining risks

- The runtime is fetched and checked at build time. The artifact verifier matches the emitted directory and Python archive against explicit source allowlists and reports a SHA-256 of the sorted file manifest. A separate review checks the Git source tree.
- Browser acceptance exercises names containing markup characters, invalid and oversized imports, worker timeout and recovery, storage quota errors, conflicting tabs and continued replay. The client writes a new IndexedDB row only after validation and an atomic comparison against the current revision.
- The default document CSP allows same-origin scripts and workers and WebAssembly compilation. About and Help serve local license notices. JavaScript and WASM MIME checks run in the browser. The initial tested boot fetches from the application origin. The host may record those asset requests.
- Pages has limited project-controlled response headers. A separately served worker does not inherit every document CSP directive. Worker isolation separates compute and memory from the UI thread. Same-origin software, compromised build inputs, and browser/runtime defects retain authority over local data. Other applications sharing the same Pages origin should be treated as part of that trust boundary.
- Bounded JSON and journal replay leave local resource-exhaustion risk within the input limits. Browser storage remains subject to privacy modes, clearing and quota. Keep backups and review supported Pyodide and browser updates.

The review found no confirmed player-input route to the specific affected native or Rust code paths listed above. The public gate still requires a reviewed dependency and licensing disposition, a successful independent CI run and a confirmed artifact revision. The current publication blocker is repository creation/access. Record the approved source and recheck advisories before dispatching it. The review does not treat the package scanner or WebAssembly isolation as comprehensive security clearance. [Milestone status](MILESTONE_7_4.md)

## Docker fallback

The optional AMD64 image remains local-only with UID 10001, a read-only root, dropped capabilities and no character-save volume. Milestone 7.3’s patched image scan reported 47 high findings across 11 distinct Debian advisories, with no critical or Python findings. Those system packages are outside the browser artifact. Public container distribution needs its own review. [Local fallback](DEPLOYMENT.md#optional-docker-fallback)

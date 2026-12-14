# Milestone 7.4 · Independent repository and candidate launch

## Baseline and version

The independent source was extracted with the reviewed snapshot generator from merged historical `main` at `9b768f2f03edef0f60949596800ab09991d563c0`. GitHub confirms PR #9 merged and the integration tree matches the accepted head `72ec990bac5609c7d2d443cfb82e07193a62a4ed`. The independent repository starts a new history. Rules modules, catalogs, historical profiles, storage keys and save schema have the accepted content. The candidate remains **1.0.0-rc.2**. The changes cover distribution notices, verification, configuration and documentation. [Accepted PR](https://github.com/taikkuus/sword-of-cepheus-character-generator/pull/9) · [Extraction and provenance](SOURCE_TRANSITION.md)

## Independent repository and deployment status

The prepared first commit is on local `main` in the independent checkout. The destination is `taikkuus/fantasy-lifepath`, with issues enabled, wiki disabled and description **Unofficial Sword of Cepheus 2e character creator with browser-local saves**. On December 14, GitHub denied the connector both GraphQL repository creation and REST `POST /user/repos` with **Resource not accessible by integration**. GitHub returns 404 for the proposed destination under the same connection.

The independent repository needs to be created as an empty private repository and granted to the Codex GitHub connection. Push the independently reviewed `main`, verify its actual CI result, then apply the authorized visibility and Pages configuration. The workflow binds the publish input to a reviewed full revision on the intended repository’s `main`. It verifies the exact static directory, runs Chromium and Firefox before publishing, records the source and artifact identifiers, and follows deployment with actual HTTPS browser tests.

**Deployment revision, Pages artifact ID and independent GitHub Actions results are pending remote access.** The intended URL is [Fantasy Lifepath on GitHub Pages](https://taikkuus.github.io/fantasy-lifepath/). Its TLS, MIME responses, public routes and 404, hosted screenshots, network behavior, measurements and hosted upgrade/rollback remain unverified. The original fork retains its current history and settings. [Deployment procedure](DEPLOYMENT.md) · [Release checklist](RELEASING.md)

## Runtime security and distribution

Retain Pyodide 314.0.8, CPython 3.14.2, Emscripten 5.0.3 and the pinned five wheels. The assessment distinguishes the Rust and CPython advisory conditions from the data paths exercised by the application. The static pages and runtime stay on one origin. PyPI advisories for the separately audited browser wheels and repaired native build environment returned zero known findings. The optional Linux image stays a separate local fallback.

The release inventory verifies the OGL and Section 15 notices, rules attribution, unchanged upstream MIT notice, exact browser wheel licenses and additional compiled and Rust notices. About links directly to the compiled and Rust notices. The source and emitted artifact exclude private inputs and Traveller functionality. [Security review](SECURITY_REVIEW.md) · [Licensing review](LICENSING_REVIEW.md)

## Independent local verification

- **Native:** 764 fantasy tests passed. The test dependency emitted one existing Starlette/httpx deprecation warning. The independent suite contains only fantasy tests.
- **Browser:** Chromium 156 and Firefox ESR 153.8 ran the static artifact at desktop and 390 px. The deterministic parity paths cover 75 commands, including Centaur adjustments, Dwarf Sorcery and spell entitlements, Revenant transformation, optional generation, career switching and separate benefit pools. Firefox ESR was driven by Selenium locally because the Playwright Firefox download host is restricted in Cloud. Full automated Firefox browser acceptance is configured in CI. The workflow passes actionlint 1.7.12 locally.
- **Static acceptance:** Chromium verifies malformed and oversized saves, MIME types, direct pages and refresh, local-only requests, markup rendered as text, license notices, worker failure and timeout recovery, IndexedDB writes, quota errors, two-tab conflicts, JSON import/export and the included 404 page. The static artifact verifier rejected an unexpected extra file and modified runtime bytes.
- **Upgrade and rollback:** A local browser kept the same origin across the accepted baseline, candidate, restored baseline and candidate again. It resumed the old character, committed a new action, and preserved the updated row after rollback and restoration. A prior JSON backup imported as a new copy, and the privately supplied schema 1 character migrated to schema 2 and resumed.
- **Docker:** The optional local image built and passed a read-only, no-network smoke test as UID 10001. After the initial Cloud certificate error, the successful build used the Cloud CA as a temporary BuildKit build secret. The CA stayed out of image layers.

The local candidate contains **41 files**, **16,188,688 bytes**, and file-manifest SHA-256 `f89b60097527f0e68aaf73e55cc6e9403960acaf8b1a8ec6888cc6bd4e710358`. The equivalent initial artifact used for the local upgrade and rollback has file-manifest SHA-256 `d381515a165033a27576b4bec716d35ebaf772a3961d9147aea33db704c3fb59`. The ZIP archive digest is separate from the canonical site file-manifest digest.

## Performance

The candidate starts with **15,782,523 bytes** of uncompressed entry page, assets and runtime files, matching the Milestone 7.3 initial resource total. The new compiled notices are requested only when opened.

Timing is from local navigation to worker readiness, including worker launch, asset transfer, compilation and initialization. Cached samples reload with eligible files in cache. Action and replay medians include test-driver messaging. Public network transfer, startup phases and hosted latency remain unmeasured.

| Browser and width | Cold | Cached | Action median | Replay median |
| --- | ---: | ---: | ---: | ---: |
| Chromium 156, 1280 px | 8.94 s | 5.92 s | 18.5 ms | 20.7 ms |
| Chromium 156, 390 px | 7.40 s | 7.30 s | — | — |
| Firefox ESR 153.8, 1280 px | 7.55 s | 7.42 s | 21.3 ms | 18.9 ms |
| Firefox ESR 153.8, 390 px | 8.48 s | 5.77 s | — | — |

Milestone 7.3 measured roughly 5–8 seconds in a comparable local environment. Current localhost timings include CPU and browser-cache variation and do not establish performance on physical mobile hardware. The app retains its loading indicator. Safari and physical mobile devices are unverified. [Milestone 7.3 baseline](BROWSER_EXECUTION.md)

## Physical mobile acceptance

On the deployed HTTPS URL:

1. Open the site on a physical phone and check cold loading, then repeat on refresh. Note handset, browser and approximate wait.
2. Select a species, assign characteristics and enter a career.
3. Complete training and resolve a career event. Check touch targets, dice feedback, scrolling and any pending choices.
4. Refresh and resume the same character at its saved action.
5. Export JSON, then import the backup as a separate copy. Check that the original remains available.

## Owner acceptance and launch drafts

- [ ] Create the private independent repository and grant it to the Codex GitHub connection.
- [ ] Review the initial commit, local technical results and independent CI. Confirm the reviewed artifact and source revision for Pages.
- [ ] Complete hosted and physical mobile acceptance, with an exported backup and tested rollback procedure.
- [ ] Approve the stable version, tag and release after accepting the hosted candidate.
- [ ] Separately approve the community and publisher messages and the historical project-moved notice.

[Draft stable notes, community announcement, publisher follow-up and historical notice](LAUNCH_DRAFTS.md)

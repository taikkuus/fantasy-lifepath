# Milestone 7.4 · Independent repository and candidate launch

## Baseline and version

The independent source was extracted with the reviewed snapshot generator from merged historical `main` at `9b768f2f03edef0f60949596800ab09991d563c0`. GitHub confirms PR #9 merged and the integration tree matches the accepted head `72ec990bac5609c7d2d443cfb82e07193a62a4ed`. The independent repository starts a new history. Rules modules, catalogs, historical profiles, storage keys and save schema have the accepted content. The launch candidate was **1.0.0-rc.2**. The changes covered distribution notices, verification, configuration and documentation. [Accepted PR](https://github.com/taikkuus/sword-of-cepheus-character-generator/pull/9) · [Extraction and provenance](SOURCE_TRANSITION.md)

## Independent repository and deployment status

The owner created the independent repository and connected it to Cloud. The reviewed initial commit `114dd0c295220881e1ab8d6a750edd6bcd989eb9` was pushed to the public repository’s default branch, `main`, on December 14. Issues are enabled. The GitHub integration returned HTTP 403, **Resource not accessible by integration**, when asked to enable Pages or update the repository description and wiki settings. [Independent source](https://github.com/taikkuus/fantasy-lifepath) · [Initial independent CI run](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49189756856)

The owner selected **GitHub Actions** as the Pages source. Independent CI passed on the reviewed commit `893347d383bbef0baaffa728ed2a17ba32704cd4`. GitHub Pages reports a successful deployment at **01:16 UTC on December 14, 2026**, with HTTPS enforced. The workflow’s verification, deployment and hosted browser jobs all passed. [Independent CI](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49189956189) · [Deployment run](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49190301985) · [Live candidate](https://taikkuus.github.io/fantasy-lifepath/)

GitHub deployment `8522757468` used Pages artifact `16707973085`, with archive digest `sha256:bce647e0e71a720fe1af817cbe94057febfdab8614e05139f4c5da16448846fb`. The deployment serves the reviewed `1.0.0-rc.2` build. The historical fork retains its history and settings. [Deployment procedure](DEPLOYMENT.md) · [Release checklist](RELEASING.md)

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

## Hosted verification

The GitHub-hosted Chromium and Firefox tests passed against the deployed HTTPS origin at 1280 and 390 px. The suite checked WebAssembly MIME types and initialization, app navigation and refresh, the custom 404, license notices, same-origin asset requests, portable and historical saves, two-tab conflicts, and storage and worker recovery. It exercised the 75-action parity paths on the hosted rules worker. The hosted test run used generated characters and isolated browser profiles.

The run’s **hosted-acceptance** artifact contains the hosted screenshots and timing log. GitHub verified the upload. The Cloud environment could read the run and its artifact metadata but its egress policy blocked downloading the artifact from GitHub’s backing storage. Hosted acceptance is verified by the successful browser job and the artifact is available through GitHub. The upgrade and rollback evidence above comes from a controlled local origin test, with the same verified build and storage keys. [Hosted browser results](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49190301985/job/151324659039) · [Hosted screenshots and timing log](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49190301985/artifacts/16708357461)

## Performance

The candidate starts with **15,782,523 bytes** of uncompressed entry page, assets and runtime files, matching the Milestone 7.3 initial resource total. The new compiled notices are requested only when opened.

Timing is from local navigation to worker readiness, including worker launch, asset transfer, compilation and initialization. Cached samples reload with eligible files in cache. Action and replay medians include test-driver messaging. Hosted cold and cached initialization and action timings are recorded in the hosted run summary and downloadable log. Those navigation-to-ready measurements combine network transfer, worker startup and initialization. They do not break out how much time each startup phase took. [Hosted measurements](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49190301985)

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

## Mobile retirement acceptance correction · 1.0.0-rc.3

The numbered material table put long reward descriptions in a column targeted by the shared `white-space: nowrap` rule. The table's intrinsic width widened the implicit grid tracks in the retirement controls and detail panel. At 320 CSS pixels the panel ended at 874 px while its parent ended at 291 px. The Roll heading occupied three lines, and the actions extended off-screen.

The controls, choice forms and benefit details use shrinkable grid tracks. Reward copy wraps normally, while numeric benefit and Service table cells keep compact columns with single-line headings. In the same 320 px case, the panel now ends at 291 px and the actions end at 279 px. Firefox at 320 px also exposed a separate overflow from the native file picker in the save toolbar. The toolbar labels now shrink to the available width. The desktop column layout is preserved. [Before at 390 px](screenshots/milestone-7.4/retirement-before-390.png) · [After at 390 px](screenshots/milestone-7.4/retirement-after-390.png)

The independent browser suite now retires a Goblin/Rogue and a Commoner in Chromium and Firefox at 320, 360, 390, 430 and 1280 CSS pixels. It switches career pools and benefit modes, cancels selections, checks wrapping and control bounds, and spends benefits on gold, materials, a skill, a package and a starting allowance. It resolves a bonused Rogue material roll and a Commoner hound choice. It also checks career previews and the rolled Service table. The published-site check can use the previous release to seed a browser-local save on the same origin, then read that save directly from the published candidate in the same browser context. Character generation rules, profiles and the save schema are unchanged.

On a physical phone, refresh the [published candidate](https://taikkuus.github.io/fantasy-lifepath/) and check **About v1.0.0-rc.3**. Resume the Goblin/Rogue character and open **Roll for a material benefit** in the Rogue pool. Check that reward descriptions wrap, **Roll** takes one line, and both the confirm and cancel controls are visible by scrolling vertically. Toggle the bonus if available, switch to gold, return to materials and cancel. Refresh again to verify the same character is available.

## Owner acceptance and launch drafts

- [x] Create the independent repository and grant it to the Codex GitHub connection.
- [x] Configure GitHub Pages to use GitHub Actions.
- [x] Verify the reviewed source and exact Pages artifact in independent CI.
- [x] Verify the hosted candidate in Chromium and Firefox.
- [ ] Complete physical mobile acceptance with an exported backup.
- [ ] Approve the stable version, tag and release after accepting the hosted candidate.
- [ ] Separately approve the community and publisher messages and the historical project-moved notice.

[Draft stable notes, community announcement, publisher follow-up and historical notice](LAUNCH_DRAFTS.md)

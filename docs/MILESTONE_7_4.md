# Milestone 7.4 · Independent repository and candidate launch

## Stable release · 1.0.0

The owner accepted the desktop and physical Android experience on `1.0.0-rc.3`, including the Goblin/Rogue retirement layout correction. The stable site uses the same rules, save schema and browser storage identifiers. All 41 files in the two local builds matched byte for byte after substituting the release version. [Open Fantasy Lifepath](https://taikkuus.github.io/fantasy-lifepath/) · [GitHub release v1.0.0](https://github.com/taikkuus/fantasy-lifepath/releases/tag/v1.0.0)

| Release record | Value |
| --- | --- |
| Deployed source | [`ef0f4686465a5e6980ab112f41edfa0bfbde3e12`](https://github.com/taikkuus/fantasy-lifepath/commit/ef0f4686465a5e6980ab112f41edfa0bfbde3e12) |
| Previous Pages revision | `2357630843c015d566af740e682029a8392ea6e0` |
| Pages deployment | `8547852431`, December 14, 2026 at 20:29 UTC |
| Pages artifact | `16807265209` |
| Pages archive SHA-256 | `e24d7bda807cca57cb49878c364c67f7610e93f4f4598494e66dc40bf343ab2c` |
| Local file manifest SHA-256 | `d45fd017cddfa75fa674e6f09d51cdc080520d01f8ac1ebd09a3e94be185c7fb` |

The independent suite passed 764 native tests with one existing Starlette/httpx deprecation warning. The Chromium and Firefox checks covered worker parity, desktop and mobile creation, JSON import/export, and retirement choices at 320, 360, 390, 430 and 1280 CSS pixels. The security refresh identified no new release blocker. The existing compiled runtime and attribution assessments apply. [Independent CI](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49384565303) · [Deployment](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49384595080) · [Security](SECURITY_REVIEW.md) · [Licensing](LICENSING_REVIEW.md)

The hosted Chromium and Firefox tests passed on the public HTTPS site. Each browser saved a generated character with the previous build at the Pages origin, loaded 1.0.0 and resumed the identical IndexedDB record. Checks also passed for worker initialization, version and Help pages, licensing notices, the issue link, JSON transfer and the retirement layouts. GitHub published the stable release from the annotated tag `v1.0.0` on the deployed source above. [Hosted checks](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49384595080/job/151994686585) · [Screenshots and log](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49384595080/artifacts/16807225428)

The historical fork now points to the independent application and repository. The transition added five lines to its README. Both historical verification workflows passed. [Historical notice](https://github.com/taikkuus/sword-of-cepheus-character-generator/commit/ac53af8fff7bd7b06c209ffc6e9a276f06a2e0e5)

For maintenance, review the Pages deployment action and its artifact upload dependency when updated pins are available. GitHub ran these Node.js 20 actions under Node.js 24 and issued deprecation warnings. Keep monitoring the pinned browser runtime and its bundled dependencies.

Safari and iOS remain unverified. Keep JSON backups because browser storage is local and can be cleared. Milestones 5 and 6 remain deferred. Future enhancements include dedicated playable and printable sheets, Foundry support and NPC generation.

## Candidate baseline and version

The independent source was extracted with the reviewed snapshot generator from merged historical `main` at `9b768f2f03edef0f60949596800ab09991d563c0`. GitHub confirms PR #9 merged and the integration tree matches the accepted head `72ec990bac5609c7d2d443cfb82e07193a62a4ed`. The independent repository starts a new history. Rules modules, catalogs, historical profiles, storage keys and save schema have the accepted content. The launch candidate was **1.0.0-rc.2**. The changes covered distribution notices, verification, configuration and documentation. [Accepted PR](https://github.com/taikkuus/sword-of-cepheus-character-generator/pull/9) · [Extraction and provenance](SOURCE_TRANSITION.md)

## Initial independent repository and candidate deployment

The owner created the independent repository and connected it to Cloud. The reviewed initial commit `114dd0c295220881e1ab8d6a750edd6bcd989eb9` was pushed to the public repository’s default branch, `main`, on December 14. Issues are enabled. The GitHub integration returned HTTP 403, **Resource not accessible by integration**, when asked to enable Pages or update the repository description and wiki settings. [Independent source](https://github.com/taikkuus/fantasy-lifepath) · [Initial independent CI run](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49189756856)

The owner selected **GitHub Actions** as the Pages source. Independent CI passed on the reviewed commit `893347d383bbef0baaffa728ed2a17ba32704cd4`. GitHub Pages reports a successful deployment at **01:16 UTC on December 14, 2026**, with HTTPS enforced. The workflow’s verification, deployment and hosted browser jobs all passed. [Independent CI](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49189956189) · [Deployment run](https://github.com/taikkuus/fantasy-lifepath/actions/runs/49190301985) · [Live candidate](https://taikkuus.github.io/fantasy-lifepath/)

GitHub deployment `8522757468` used Pages artifact `16707973085`, with archive digest `sha256:bce647e0e71a720fe1af817cbe94057febfdab8614e05139f4c5da16448846fb`. The deployment serves the reviewed `1.0.0-rc.2` build. The historical fork retains its history and settings. [Deployment procedure](DEPLOYMENT.md) · [Release checklist](RELEASING.md)

## Runtime security and distribution

Retain Pyodide 314.0.8, CPython 3.14.2, Emscripten 5.0.3 and the pinned five wheels. The assessment distinguishes the Rust and CPython advisory conditions from the data paths exercised by the application. The static pages and runtime stay on one origin. PyPI advisories for the separately audited browser wheels and repaired native build environment returned zero known findings. The optional Linux image stays a separate local fallback.

The release inventory verifies the OGL and Section 15 notices, rules attribution, unchanged upstream MIT notice, exact browser wheel licenses and additional compiled and Rust notices. About links directly to the compiled and Rust notices. The source and emitted artifact exclude private inputs and Traveller functionality. [Security review](SECURITY_REVIEW.md) · [Licensing review](LICENSING_REVIEW.md)

## Initial candidate local verification

- **Native:** 764 fantasy tests passed. The test dependency emitted one existing Starlette/httpx deprecation warning. The independent suite contains only fantasy tests.
- **Browser:** Chromium 156 and Firefox ESR 153.8 ran the static artifact at desktop and 390 px. The deterministic parity paths cover 75 commands, including Centaur adjustments, Dwarf Sorcery and spell entitlements, Revenant transformation, optional generation, career switching and separate benefit pools. Firefox ESR was driven by Selenium locally because the Playwright Firefox download host is restricted in Cloud. Full automated Firefox browser acceptance is configured in CI. The workflow passes actionlint 1.7.12 locally.
- **Static acceptance:** Chromium verifies malformed and oversized saves, MIME types, direct pages and refresh, local-only requests, markup rendered as text, license notices, worker failure and timeout recovery, IndexedDB writes, quota errors, two-tab conflicts, JSON import/export and the included 404 page. The static artifact verifier rejected an unexpected extra file and modified runtime bytes.
- **Upgrade and rollback:** A local browser kept the same origin across the accepted baseline, candidate, restored baseline and candidate again. It resumed the old character, committed a new action, and preserved the updated row after rollback and restoration. A prior JSON backup imported as a new copy, and the privately supplied schema 1 character migrated to schema 2 and resumed.
- **Docker:** The optional local image built and passed a read-only, no-network smoke test as UID 10001. After the initial Cloud certificate error, the successful build used the Cloud CA as a temporary BuildKit build secret. The CA stayed out of image layers.

The local candidate contains **41 files**, **16,188,688 bytes**, and file-manifest SHA-256 `f89b60097527f0e68aaf73e55cc6e9403960acaf8b1a8ec6888cc6bd4e710358`. The equivalent initial artifact used for the local upgrade and rollback has file-manifest SHA-256 `d381515a165033a27576b4bec716d35ebaf772a3961d9147aea33db704c3fb59`. The ZIP archive digest is separate from the canonical site file-manifest digest.

## Initial candidate hosted verification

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

Milestone 7.3 measured roughly 5–8 seconds in a comparable local environment. Current localhost timings include CPU and browser-cache variation and do not establish performance on physical mobile hardware. The app retains its loading indicator. Physical mobile testing followed this initial benchmark. Safari remains unverified. [Milestone 7.3 baseline](BROWSER_EXECUTION.md)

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

## Owner acceptance

- [x] Create the independent repository and grant it to the Codex GitHub connection.
- [x] Configure GitHub Pages to use GitHub Actions.
- [x] Verify the reviewed source and exact Pages artifact in independent CI.
- [x] Verify the hosted candidate in Chromium and Firefox.
- [x] Owner completed desktop and physical Android acceptance, including the retirement correction.
- [x] Owner approved stable 1.0.0, the annotated tag and GitHub release.
- [x] Owner approved the historical README transition.

The community and publisher messages are prepared for the owner to send separately.

[Stable release notes](RELEASE_1_0_0.md)

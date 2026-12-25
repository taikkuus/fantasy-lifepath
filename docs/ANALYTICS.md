# Optional GitHub Pages analytics

Only the reviewed production publish build reads this GitHub Actions variable. Ordinary pushes, PR checks and local builds default to off. No account or token is needed to build or test.

1. Once you have a hosted GoatCounter site, copy just its public site code (the label before `.goatcounter.com`). Use lowercase ASCII letters, digits and internal hyphens, 1–63 characters. Never supply a URL or API key. Check the spelling against your site's settings. Validation checks syntax only.
2. In [repository settings](https://github.com/taikkuus/fantasy-lifepath/settings/variables/actions), choose **Secrets and variables → Actions → Variables → New repository variable**. Name it `GOATCOUNTER_CODE`, enter the code and save.
3. Changing a variable does not publish. After review and merge, copy the full 40-character SHA of the current reviewed main commit. Under **Actions → Fantasy static site → Run workflow**, select **main**, check **Publish**, paste that SHA into **revision**, optionally enter the previously published SHA in **previous_revision** for the save upgrade check, then run and follow the usual Pages approvals. Check verify, deploy and verify-hosted. Remove the variable and repeat the publish process to disable it. Already open tabs keep their build until reload.

## What leaves the browser

Only https://taikkuus.github.io/fantasy-lifepath/ sends a visit on document load (`p=/fantasy-lifepath/`), `character-completed` on transition into done after an action and `character-exported` on initiating a character JSON download. The exact /fantasy-lifepath/help/ document sends `help-viewed` on load. Events send only `p=<fixed name>&e=1`. Resuming, rendering and autosaving do not count as completions. Downloads can be cancelled after initiation.

The bundled client uses GoatCounter's [stable pixel parameters](https://www.goatcounter.com/help/pixel) via a nonblocking HTTPS GET. This keeps third-party scripts out of the page. We omit cookies, referrer, query and fragment values, title, screen data, identifiers and character details. The browser still transmits IP and standard headers. GoatCounter can estimate unique visitors from connection metadata. See [provider privacy](https://www.goatcounter.com/help/privacy). Use aggregate counts only. No replay or profiles. The public endpoint can receive spoofed counts. Offline signals, blockers, automation, privacy settings and navigation can cause undercounts. There is no retry, queue or background sync.

Choose **Analytics & privacy → Skip future counts** or use Help. The choice is local to this browser and origin. Global Privacy Control, Do Not Track, WebDriver and unavailable storage suppress counting. Missing or malformed codes leave the client unloaded and the content security policy restricted to local connections.

Run `python -m tests.soc2_analytics_smoke` with the project's development dependencies and Playwright browsers. It builds test variants and intercepts requests at the production URL using local files and a synthetic code. No live analytics service is contacted.

Provider references include [setup](https://www.goatcounter.com/help/start), [JavaScript](https://www.goatcounter.com/help/js), [events](https://www.goatcounter.com/help/events) and [excluding development](https://www.goatcounter.com/help/skip-dev).

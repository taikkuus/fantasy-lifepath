# Optional GitHub Pages analytics

The reviewed production publish build defaults to the public site code `fantasy-lifepath`. No setup or API key is required. Ordinary pushes, PR checks and default local builds leave analytics off. Private previews cannot count.

## Publish, override or disable

1. To use the default, leave `GOATCOUNTER_CODE` unset. To override it, open [repository Actions variables](https://github.com/taikkuus/fantasy-lifepath/settings/variables/actions) and create or edit `GOATCOUNTER_CODE`. Use only the public label before `.goatcounter.com` (1–63 lowercase ASCII letters, digits or internal hyphens). Verify the spelling yourself. Never enter a token or URL.
2. **To disable**, set the variable to a single hyphen (`-`) and republish, or revert the integration and publish the reviewed revert. Any nonempty malformed override disables the client. Deleting or clearing the variable restores the default on the next publish. Do not enter `off`, which is a valid site label.
3. Changing a variable does not publish. After review and merge, copy the full 40-character SHA of the current reviewed main commit. Under **Actions → Fantasy static site → Run workflow**, select **main**, check **Publish**, paste that SHA into **revision**, optionally enter the previously published SHA in **previous_revision** for the save upgrade check, then run and follow the usual Pages approvals. Check verify, deploy and verify-hosted. Already open tabs keep their build until reload.

## What leaves the browser

Only https://taikkuus.github.io/fantasy-lifepath/ sends a visit on document load (`p=/fantasy-lifepath/`), `character-completed` on transition into done after an action and `character-exported` on initiating a character JSON download. The exact /fantasy-lifepath/help/ document sends `help-viewed` on load. Events send only `p=<fixed name>&e=1`. Resuming, rendering and autosaving do not count as completions. Downloads can be cancelled after initiation.

The bundled client uses GoatCounter's [stable pixel parameters](https://www.goatcounter.com/help/pixel) via a nonblocking HTTPS GET. This keeps third-party scripts out of the page. We omit cookies, referrer, query and fragment values, title, screen data, identifiers and character details. The browser still transmits IP and standard headers. GoatCounter can estimate unique visitors from connection metadata. See [provider privacy](https://www.goatcounter.com/help/privacy). Use aggregate counts only. No replay or profiles. The public endpoint can receive spoofed counts. Offline signals, blockers, automation, privacy settings and navigation can cause undercounts. There is no retry, queue or background sync.

Choose **Analytics & privacy → Skip future counts** or use Help. The choice is local to this browser and origin. Global Privacy Control, Do Not Track, WebDriver and unavailable storage suppress counting. Empty or malformed build inputs leave the client unloaded and the content security policy restricted to local connections.

Run `python -m tests.soc2_analytics_smoke` with the project's development dependencies and Playwright browsers. It builds test variants and intercepts requests at the production URL using local files and a synthetic code. No live analytics service is contacted.

Provider references include [setup](https://www.goatcounter.com/help/start), [JavaScript](https://www.goatcounter.com/help/js), [events](https://www.goatcounter.com/help/events) and [excluding development](https://www.goatcounter.com/help/skip-dev).

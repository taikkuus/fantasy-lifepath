# Fantasy Lifepath source transition

## Provenance

Fantasy Lifepath started as a fantasy character generator in the fork `taikkuus/sword-of-cepheus-character-generator`. The independent project was extracted from the merged Milestone 7.3 integration at `9b768f2f03edef0f60949596800ab09991d563c0`. Its tree matches the accepted PR #9 head `72ec990bac5609c7d2d443cfb82e07193a62a4ed`. The old repository retains the full upstream ancestry and original MIT licensing. The snapshot preserves the notice and credits avorial’s original project. [Accepted integration](https://github.com/taikkuus/sword-of-cepheus-character-generator/commit/9b768f2f03edef0f60949596800ab09991d563c0) · [Original project](https://github.com/avorial/MG-traveller-character-generator)

| Retained | Purpose |
| --- | --- |
| `app/engine/soc2*.py` and `app/data/soc2/*.json` | All accepted fantasy rules, tables, presentations and historical profiles. |
| `app/soc2_service.py`, `app/soc2_worker.py`, `app/static/js/soc2*.js` and `app/templates/soc2*.html` | Native and browser rules bridge, UI, browser storage, and static page generation. |
| `app/static/css/style.css` and `soc2.css` | Shared interface styles with retained MIT attribution. |
| `app/fantasy.py`, `soc2_browser.py`, `soc2_pages.py`, Docker and Compose | Optional stateless HTTP fallback and local self-hosting. |
| `app/soc2.py` and `tests/fantasy_dev.py` | Local filesystem-save migration and fixtures for historical tests. |
| Fantasy tests, rule decisions, screenshots, release docs, notices and Actions | Independent builds, regression coverage, review and release preparation. |

Excluded families include the combined app and Traveller entry point, Traveller engine and data, robots, NPC generation, templates, PDF/Foundry export, AI integrations, associated examples and tests, the inherited `VERSION`, and old container publishing workflows. Private rulebooks, extracts, user saves, logs, credentials, correspondence and Git history are outside the allowlist.

## Reproduce the extraction

From the historical repository, create a detached worktree at the integration commit. Using that worktree and its fantasy development requirements, run `python scripts/make_fantasy_snapshot.py ../fantasy-lifepath`. Layer the independent project’s Milestone 7.4 distribution review and CI changes onto that baseline. The historical Git history and complete original software notice are preserved at their respective locations.

The intended independent repository is `taikkuus/fantasy-lifepath`, with `main` as the default branch and issues enabled. Its initial commit records the historical integration explicitly. Keep the source private until the distribution review is complete. The project-moved notice remains a draft pending hosted acceptance and owner approval. [Transition status](MILESTONE_7_4.md) · [Draft notice](LAUNCH_DRAFTS.md#historical-fork-notice-draft)

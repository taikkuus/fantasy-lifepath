# Changelog

## 1.0.0 · First stable release

- Promotes the desktop and Android accepted build, including the mobile retirement layout and narrow Firefox save toolbar fixes.
- Supports human and non-human lifepaths, optional generation settings, browser-local saves and JSON backup and transfer.
- Retains existing save formats, rules profiles and storage identifiers. [Release notes](docs/RELEASE_1_0_0.md)

## 1.0.0-rc.3 · Mobile retirement layout

- Retirement benefit tables, detail panels and actions fit narrow screens. Material descriptions wrap, and numeric table headings stay on one line.
- Browser regression coverage exercises retirement benefits at 320, 360, 390, 430 and 1280 CSS pixels in Chromium and Firefox.

## 1.0.0-rc.2 · Browser execution and source separation

- Runs the existing Python rules engine in a dedicated browser worker with pinned, same-origin Pyodide and Python packages.
- Keeps IndexedDB, historical save replay, generation settings, and the existing lifepath without changing the save schema or rules profiles.
- Identifies Fantasy Lifepath as an unofficial Sword of Cepheus 2e Character Creator with publisher permission and retains separate software, rules and runtime notices.
- Adds a fantasy-only snapshot, static verification and an owner-dispatched GitHub Pages workflow.

## 1.0.0-rc.1 · Release preparation

- Gives Fantasy Lifepath an independent application version, favicon, About and Help pages, and links to the applicable notices.
- Prepares the standalone Compose package, CI verification, manually authorized registry publishing, and user, development and release documentation.
- Adds default production response headers, pins the runtime build inputs, and checks route isolation and compatibility with existing IndexedDB saves.

## Implemented milestones

- **7.1:** Browser-local save library, validated stateless rules processing, local legacy migration, and a standalone read-only production image.
- **4:** Twelve non-human species, dedicated careers and allowances, and the Centaur, Dwarf and Revenant workflows.
- **3:** Persistent generation preferences, point allocation, optional term lengths, random training, career switching, retirement ranks and campaign packages.
- **2 and 2.1:** All twelve human careers, comprehensive event and benefit paths, traits and magic, reference popovers, naming and save management.
- **0 through 1.1:** Project audit, Barbarian lifepath foundation, deterministic replay, versioned JSON saves, and initial playtest refinements.

Playable and printable sheets, Foundry VTT, and NPC or batch creation are deferred for Fantasy Lifepath.

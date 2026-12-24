# Fantasy Lifepath 1.0.0

[Stable release notes](docs/RELEASE_1_0_0.md) · [GitHub release](https://github.com/taikkuus/fantasy-lifepath/releases/tag/v1.0.0)

**Sword of Cepheus 2e Character Creator** is a free, unofficial companion for building characters. Keep the applicable rulebooks at your table and work with your referee on outcomes that require adjudication.

[Open Fantasy Lifepath](https://taikkuus.github.io/fantasy-lifepath/) · [Report an application bug or rules discrepancy](https://github.com/taikkuus/fantasy-lifepath/issues/new/choose)

![Characteristic assignment](docs/screenshots/milestone-7.3/characteristics-1280.png)

Choose a species, generate characteristics and progress through career training, events, injuries, aging and retirement. Build human and non-human characters with standard and supported optional rules, then review skills, traits, spells and referee-defined rewards. Foundry integration, dedicated playable sheets and NPC generation are possible future work.

## Saves and privacy

The site downloads the Python runtime and application files. Initialization may take several seconds. Character creation and save validation run in the browser. The application keeps characters in IndexedDB and processes character contents on your device. GitHub Pages may log ordinary file requests.

Use **Manage characters** to export JSON backups. Clearing site data can remove your characters. To move to another browser, device or origin, export each character from the old library and import its JSON in the new one. [User guide](docs/USER_GUIDE.md)

## Run locally

Use Python 3.12 to reproduce the verification environment. After creating a virtual environment, install the development requirements, build the static site and serve it on localhost:

```sh
python -m pip install --upgrade pip==26.3.1
python -m pip install -r requirements-fantasy-dev.txt
python scripts/build_fantasy.py
python scripts/verify_fantasy_artifact.py dist/site/fantasy-lifepath
python -m http.server 2027 --bind 127.0.0.1 --directory dist/site
```

Open [the local character creator](http://127.0.0.1:2027/fantasy-lifepath/). The build verifies the pinned runtime download and includes it with the static files. For optional local FastAPI and Docker self-hosting, see the separate fallback instructions. [Deployment](docs/DEPLOYMENT.md) · [Development and tests](docs/DEVELOPMENT.md) · [Maintainer guide](docs/MAINTAINER-GUIDE.md)

## Attribution

Fantasy Lifepath builds on avorial’s original Traveller Character Creator. Stellagama Publishing granted permission for the project’s use of the Sword of Cepheus name. The project credits the core rules, the condensed reference by T.W. Wombat and the applicable OGL and SRD sources. [Stellagama Publishing](https://www.drivethrurpg.com/browse/pub/9571/Stellagama-Publishing) · [Original project](https://github.com/avorial/MG-traveller-character-generator)

[MIT software notice](LICENSE) · [Open Game License](licenses/OGL-1.0a.txt) · [Rules-content notices](licenses/RULES-CONTENT.md) · [Runtime notices](licenses/BROWSER-RUNTIME.md) · [Milestone 7.4](docs/MILESTONE_7_4.md)

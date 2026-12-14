# Fantasy Lifepath distribution review

Technical assessment dated **December 14, 2026**. This review concerns the fantasy-only source and static candidate built from the accepted Milestone 7.3 implementation. It records the artifact, evidence and remaining decisions.

## Permission and identity

On December 13, 2026, Omer Golan-Joel of Stellagama Publishing gave the project owner written permission for the described free, open-source project. Its documented scope includes the Sword of Cepheus name, hosted and self-hosted availability, AI-assisted development, and the source-cited mechanics and paraphrases in the described application. The owner holds the original correspondence privately.

Use **Fantasy Lifepath — Sword of Cepheus 2e Character Creator** and identify it as an unofficial community tool. The publisher permission covers the scope of the request. Third-party material retains its applicable terms. [Stellagama Publishing catalog](https://www.drivethrurpg.com/browse/pub/9571/Stellagama-Publishing)

## Rules content

- Core pp. 361–364 supply the complete OGL 1.0a text and Section 15 acknowledgements. The repository copy was compared with those printed pages. The normalized differences are page markers and two split words in the source transcription. The license and Section 15 notices ship together.
- The Open Game Content declaration covers the game mechanics, factual tables and their mechanical paraphrases. The thirteen catalog files, reference displays, rules documentation and cited page ranges identify the sources. A local comparison of twelve-word sequences across catalog strings and both reference PDFs found no continuous matches. This is an additional check alongside the source map and Product Identity review.
- The application uses neutral spell names where the source identifies proper names, with independently written descriptions of procedures and outcomes. Private pages, artwork and trade dress are absent. Ordinary species and career labels remain functional rules references.
- The core attributes SRD 5.1 material to Wizards of the Coast LLC under CC BY 4.0. The project keeps attribution, links to the SRD and license, and identifies its implementation as an adaptation. The supplementary Condensed Character Creation guide credits T.W. Wombat. Its identified contribution here is the documented martial career classification. The guide’s house-rule tables and layouts are outside the release.
- Revisit attribution and permissions if additional material is introduced. Product Identity outside Stellagama’s authority and independently sourced third-party expression still require their own review. The technical source review did not identify specific unresolved material that needs removal from the reviewed snapshot.

[Open Game License and Section 15](../licenses/OGL-1.0a.txt) · [Rules declarations and SRD attribution](../licenses/RULES-CONTENT.md) · [Rules provenance](RULES.md) · [Recorded rules decisions](RULE_DECISIONS.md)

## Software and compiled notices

The original 2026 avorial MIT notice is identical to the historical fork’s notice. The independent release attributes the inherited interface and shared software to avorial and identifies the Fantasy Lifepath adaptation. The static artifact includes the project-created favicon, system font stacks and generated test screenshots in source documentation. The site ships the favicon and styles.

The verified site contains unmodified Pyodide 314.0.8, CPython 3.14.2, the five versioned Python wheels and the AOT-compiled runtime. Its source and notice set includes Pyodide MPL 2.0, CPython notices, the wheel licenses, Emscripten notices and pinned native source references. Milestone 7.4 adds combined notices for the compiled runtime and the exact tagged pydantic-core Rust lock. The Cargo crate license texts were read from registry archives verified against their lock hashes. The two target-specific lock entries without an archived notice file, `r-efi` and `wit-bindgen-rt`, correspond to UEFI and WASI support, outside the Emscripten wheel target. The notice inventory conservatively includes additional feature, tooling and target entries from that lock without claiming all of them are linked.

About links to the software, rules, OGL, browser-runtime and compiled-runtime notices. Static artifact verification compares the actual notice bytes with reviewed source. Matching upstream source and build inputs are referenced alongside the covered executable files.

[Original Traveller Character Creator](https://github.com/avorial/MG-traveller-character-generator) · [MIT notice](../LICENSE) · [Browser notices](../licenses/BROWSER-RUNTIME.md) · [Compiled notices](../licenses/browser/compiled-runtime-notices.txt) · [Rust notices](../licenses/browser/pydantic-core-rust-notices.txt)

## Artifact inspection

The independent tree has the fantasy engine, historical selectors, rules catalogs, browser UI, optional local HTTP/Docker fallback, tests, documentation, issue templates and verification workflow. The generated static directory contains pages, ten frontend assets, pinned runtime files, the allowlisted fantasy engine ZIP and notices. The original source history, Traveller application and data, private rulebooks and extracts, personal JSON saves, credentials and permission correspondence are outside both inventories.

Distribution of the historical fork remains a separate owner decision. Review any new content against the attribution and Product Identity boundaries above. The status and owner actions for the independent launch are recorded separately. [Source transition](SOURCE_TRANSITION.md) · [Milestone 7.4](MILESTONE_7_4.md)

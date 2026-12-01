# Changelog

Versions of the FAIRmorph Specification ([1.7](spec/01-overview.md#17-versioning)). Until v0.2 the specification was kept in the FAIRmorph Engine repository, where its history stays; v0.1 is [`docs/spec/` of Engine v0.1.0](https://github.com/FAIRmorph/fairmorph-engine/tree/v0.1.0/docs/spec).

## Unreleased

- Follow-up updates merge by fixed rules (ADR 26): the automation app updates Engine pins, the example copy and references to FAIRmorph/.github; they and Dependabot updates of patch and minor versions merge when every required check passes (9.3, 9.4 (7)).
- CI runs on every push to `main` in every repository, with one required check `required`; Engine pull requests also show the Workbench integration and the real-data validation against the Engine commit under review (9.3).
- A release of the Engine or the Workbench keeps its evidence as attested release files: test reports, coverage and, for the Engine, the real-data validation of the released commit; READMEs show the latest CI run on `main` as a badge (9.3).
- *Partial* and *Planned* are defined with *Demonstrated* (1.6, glossary).
- The demonstrator is done when its whole path meets the definition of done; no specification version is tied to it (1.4, 3.3, glossary).

## v0.2 – 2026-11-30

- Every capability announced for the funded development is specified at the depth of the exports and marked *Planned*: Excel workbooks, image metadata, structural checks with Frictionless and datasets in several files (5.5); other kinds of data and automation (5.8); the guided dialog, preview, manual corrections, geographic and metadata checks (5.9–5.12); vocabulary references (5.13); the beta and the Python interface (4.9, 4.10); measured limits and tests with researchers (9.6, 9.7); open questions (6.6); RO-Crate as backlog (8.10); architecture decisions 20–25.
- The Workbench shows the RUN identifier, the Engine version and the checksums of the source files (5.6).
- CI shows test coverage with a lower bound, and the specification states what coverage does not show (9.3, 9.8).
- The specification moves to this repository, imported from FAIRmorph Engine commit `06752bf`; 4.7 (3) and 9.3 name it.

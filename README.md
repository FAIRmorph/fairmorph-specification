# FAIRmorph Specification

[![Specification checks on main](https://github.com/FAIRmorph/fairmorph-specification/actions/workflows/check.yml/badge.svg?branch=main&event=push)](https://github.com/FAIRmorph/fairmorph-specification/actions/workflows/check.yml?query=branch%3Amain+event%3Apush)

**What FAIRmorph does and guarantees, and why it is built this way.**

The specification is the reference for the [FAIRmorph Engine](https://github.com/FAIRmorph/fairmorph-engine), the [Workbench](https://github.com/FAIRmorph/fairmorph-workbench) and their documentation: principles and invariants, architecture, lifecycles, domain model, contracts, exports, quality and evidence, and the architecture decisions. It describes the target design and marks what the current proof of concept demonstrates and what is planned.

- **Read it:** [FAIRmorph Specification v0.2](spec/README.md), also on the website at [fairmorph.org/spec](https://www.fairmorph.org/spec/).
- **Versions:** each version is a release of this repository; what changed is in the [changelog](CHANGELOG.md).
- **Contracts:** the machine-readable contracts (JSON Schema) are part of the Engine package, not of this repository ([7.1](spec/07-contracts.md#71-form-and-ownership)).
- **Checks:** every pull request and every push to `main` checks the links and anchors and the version named in the specification ([9.3](spec/09-quality-and-evidence.md#93-continuous-integration)).

## How FAIRmorph is developed

[How FAIRmorph is developed](https://www.fairmorph.org/#how-fairmorph-is-developed) and the [contribution guide](https://github.com/FAIRmorph/.github/blob/main/CONTRIBUTING.md). Licensed under the [Apache License 2.0](LICENSE).

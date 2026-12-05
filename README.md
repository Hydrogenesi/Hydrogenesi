# Hydrogenesi

[![Project status: architecture documentation](https://img.shields.io/badge/status-architecture--documentation-blue)](README.md)
[![TAU architecture: v1.0.0](https://img.shields.io/badge/TAU-v1.0.0-green)](tau-architecture.svg)
[![Documentation release: v0.1.0](https://img.shields.io/badge/release-v0.1.0-lightgrey)](RELEASE-NOTES-v0.1.0.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**Independent research archive and software laboratory**

This repository contains architecture documentation, diagrams, and research notes related to the TAU architecture.

It should be interpreted as an architecture documentation repository rather than an installable software package, runtime implementation, or scientific-analysis framework.

## Table of Contents

- [Overview](#overview)
- [TAU Architecture](#tau-architecture)
- [Repository Contents](#repository-contents)
- [Architecture Diagram](#architecture-diagram)
- [Version Information](#version-information)
- [Changelog](#changelog)
- [Installation](#installation)
- [Local Preview](#local-preview)
- [Evidence Status](#evidence-status)
- [Future Work](#future-work)
- [Contributions](#contributions)
- [License](#license)

## Overview

The repository contains research papers, working documents, and TAU architecture documentation. Areas of interest include MHD, quantum mechanics, hydrogen, nuclear chemistry, Python, and research software.

## TAU Architecture

TAU v1.0.0 is described as a layered architectural model organized around four primary execution domains:

| Layer | Symbol | Identifier |
|:---|:---:|---:|
| Core | ◎ | 8800 |
| Apex Engine | ▲ | 7100 |
| Geometry | ∞ | 8100 |
| Shell | ◯ | 8900 |

TUA is described through identity, continuity, orientation, and apex concepts. Ω (Omega), Σ (Sigma), and Φ (Phi) are identified as invariant roles. This is conceptual documentation, not evidence of a deployed runtime or executable implementation.

## Repository Contents

| File | Purpose |
|:---|:---|
| `README.md` | Repository overview and architecture documentation |
| `tau-architecture.svg` | Architecture visualization |
| `RELEASE-NOTES-v0.1.0.md` | Documentation release notes |
| `LICENSE` | MIT license terms |
| `scripts/check_readme_links.py` | Local README link validation |

## Architecture Diagram

Open [`tau-architecture.svg`](tau-architecture.svg) in a browser or SVG-capable editor. The file is present in the repository, but a separate SVG rendering test has not been recorded.

## Version Information

| Item | Version |
|:---|:---|
| TAU Architecture | v1.0.0 |
| Documentation Release | v0.1.0 |
| Proposed Release Tag | `tau-architecture-v0.1.0` (not independently verified) |

## Changelog

### v0.1.0

- Added TAU architecture documentation.
- Added `tau-architecture.svg`.
- Added `RELEASE-NOTES-v0.1.0.md`.
- Established architecture version v1.0.0.
- Added evidence-status and repository-link documentation.

See [Release Notes](RELEASE-NOTES-v0.1.0.md) for details.

## Installation

This repository is documentation-focused and is not distributed as an evidenced software package. Clone the repository to read its local files:

```bash
git clone https://github.com/Hydrogenesi/Hydrogenesi.git
cd Hydrogenesi
```

No package installation is required to read the documentation or view the SVG.

## Local Preview

Serve the repository locally with Python 3:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/` in a browser.

## Evidence Status

The repository evidence available for review supports documentation and diagram artifacts. It does not establish runtime implementation or validation.

| Area | Evidence-based status |
|:---|:---|
| Architecture documentation | Present; README content inspected |
| Architecture diagram | Present in repository tree; rendering not verified |
| Release notes | Present; draft content inspected |
| Runtime implementation | Not verified |
| CI/CD infrastructure | Not found in the reviewed repository tree |
| Automated testing | Not found in the reviewed repository tree |
| Scientific pipeline | Not verified; described as future scope |
| TAU JSON Schema | Not found as a standalone file in the reviewed repository tree |
| TAU interface contract or OpenAPI file | Not found in the reviewed repository tree |

## Future Work

Potential additions may include:

- TAU JSON Schema
- TAU interface contract
- OpenAPI-style architecture specification
- Validation tooling
- Runtime infrastructure
- Scientific workflow integration

These items remain future work unless separately implemented and verified.

## Contributions

The repository and its architecture documentation are maintained by **James Stanley (Hydrogenesi)**.

Contributions are welcome through GitHub Issues and Pull Requests. Areas of interest include architecture review, documentation, diagrams, technical corrections, consistency, and traceability.

Contributors should distinguish clearly between proposed, documented, implemented, and verified work.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for the full terms.

---

[Repositories](https://github.com/Hydrogenesi?tab=repositories) · [Projects](https://github.com/Hydrogenesi?tab=projects) · [Profile](https://github.com/Hydrogenesi)

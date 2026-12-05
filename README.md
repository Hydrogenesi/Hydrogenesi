# Hydrogenesi

![Project status: architecture documentation](https://img.shields.io/badge/status-architecture--documentation-blue) ![TAU architecture: v1.0.0](https://img.shields.io/badge/TAU-v1.0.0-green) ![Documentation release: v0.1.0](https://img.shields.io/badge/release-v0.1.0-lightgrey)

**Independent research archive and software laboratory**

Hydrogenesi is a research and documentation repository exploring hydrogen, nuclear systems, fluid dynamics, and the boundary between classical and quantum mechanics. The TAU materials currently documented here describe an architecture; repository evidence does not establish a deployed TAU runtime or scientific pipeline.

## Table of Contents

- [Overview](#overview)
- [TAU Architecture](#tau-architecture)
- [Repository Contents](#repository-contents)
- [Architecture Diagram](#architecture-diagram)
- [Version Information](#version-information)
- [Installation](#installation)
- [Local Preview](#local-preview)
- [Evidence Status](#evidence-status)
- [Future Work](#future-work)
- [Contributions](#contributions)
- [License](#license)

## Overview

The repository contains research papers, working documents, and TAU architecture documentation. Areas of interest include MHD, quantum mechanics, hydrogen, nuclear chemistry, Python, and research software.

## TAU Architecture

TAU v1.0.0 is described as four runtime layers coordinated by TUA. This is a conceptual architecture specification, not evidence that the services, commands, or API endpoints are implemented or deployed.

TUA is described through four concepts: **identity**, **continuity**, **orientation**, and **apex**. The runtime layer model is:

| Layer | ID | Symbol | State fields described |
|:---|---:|:---:|:---|
| Core | 8800 | ◎ | `curvature`, `spin_rate`, `core_integrity`, `invariant_set` |
| Apex Engine | 7100 | ▲ | `pulse_strength`, `operator_phase`, `field_cohesion`, `apex_validity` |
| Geometry | 8100 | ∞ | `harmonic_profile`, `phase_alignment`, `geometry_stability`, `resonance_load`, `identity_cohesion` |
| Shell | 8900 | ◯ | `boundary_pressure`, `exposure_level`, `interface_status`, `shell_integrity` |

The proposed dependency path is **TUA → ◎ Core → ▲ Apex Engine → ∞ Geometry → ◯ Shell**. Ω (Omega), Σ (Sigma), and Φ (Phi) are identified as invariant roles in the architecture material. Their formal schema definitions are proposed future work.

## Repository Contents

The repository root includes research documents and the following TAU-related files:

- `README.md` — repository overview and architecture documentation
- `tau-architecture.svg` — architecture visualization
- `RELEASE-NOTES-v0.1.0.md` — draft documentation release notes

A complete, current inventory is available in the [repository file list](https://github.com/Hydrogenesi/Hydrogenesi).

## Architecture Diagram

[Open `tau-architecture.svg`](tau-architecture.svg) to view the TAU layer and command-flow diagram. The file is present in the reviewed repository tree; a separate rendering validation has not been recorded.

## Version Information

- **Architecture specification:** TAU v1.0.0 (documented)
- **Documentation release:** TAU Architecture v0.1.0 (draft)
- **Proposed tag:** `tau-architecture-v0.1.0` (not verified as an existing repository tag)

## Installation

This repository is documentation-focused and is not currently evidenced as an installable software package. To obtain the files locally:

```bash
git clone https://github.com/Hydrogenesi/Hydrogenesi.git
cd Hydrogenesi
```

No package installation is required to read the Markdown documentation or view the SVG with a browser or SVG-capable application.

## Local Preview

To serve the repository files locally with Python 3:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/` in a browser.

## Evidence Status

This summary reflects inspection of the repository tree and the listed file contents at reviewed commit [`849e253a1628ae4b5b8dfe2422acd712f8624107`](https://github.com/Hydrogenesi/Hydrogenesi/commit/849e253a1628ae4b5b8dfe2422acd712f8624107). Presence or documentation is not the same as execution or validation.

| Area | Evidence-based status |
|:---|:---|
| Architecture documentation | Present; README content inspected |
| Architecture diagram | Present in repository tree; rendering not verified |
| Release notes | Present; draft content inspected |
| Runtime implementation | Not verified |
| CI/CD workflows | Not found in the reviewed repository tree |
| Automated tests | Not found in the reviewed repository tree |
| Scientific pipeline | Not verified; described as future scope |
| TAU schema and interface contract files | Not found as standalone files in the reviewed repository tree |

## Future Work

The documented roadmap proposes formal invariant schemas, runtime integration, scientific data integration, and eventual end-to-end validation. These are plans, not claims of current implementation. See [the draft release notes](RELEASE-NOTES-v0.1.0.md) for the stated roadmap and scope.

## Contributions

Documentation improvements, technical corrections, and architecture review are welcome through GitHub issues or pull requests. Please distinguish proposed designs from implemented or verified repository behavior, and include reproducible evidence for implementation and validation claims.

## License

The reviewed repository tree includes `MIT License.docx`, but no standard root-level `LICENSE` file was identified in that review. Refer to the repository copy and confirm its terms before relying on a license grant.

---

[Repositories](https://github.com/Hydrogenesi?tab=repositories) · [Projects](https://github.com/Hydrogenesi?tab=projects) · [Profile](https://github.com/Hydrogenesi)

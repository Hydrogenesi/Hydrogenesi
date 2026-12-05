# Release Notes: TAU Infrastructure v0.1.0

**Release type:** Initial infrastructure release  
**Status:** Draft  
**Tag:** `tau-infra-v0.1.0`

## Overview

TAU Infrastructure v0.1.0 establishes the foundational architecture, interface definitions, validation framework, and reproducible dependency and CI infrastructure for the TAU ecosystem.

This release formalizes architecture and platform infrastructure. It does not claim implementation of scientific execution, DESI integration, classifier workflows, or feasibility analysis.

## Highlights

### Architecture foundation

- Formal TAU architecture specification
- Versioned runtime model
- TUA concepts: identity, continuity, orientation, and apex
- TAU layers:
  - ◎ Core (8800)
  - ▲ Apex Engine (7100)
  - ∞ Geometry (8100)
  - ◯ Shell (8900)
- Ω, Σ, and Φ invariant roles
- Standalone architecture diagram and command dependency documentation

### Interface contracts

- Versioned TAU interface contract
- Command definitions and layer mappings
- State-variable definitions
- Command-to-state relationships
- Diagnostic and override models

## Infrastructure

- Append-only audit-history model
- Atomic audit-write design
- Structured JSON event records
- Exponential-backoff retry model
- Retry-exhaustion and lock-timeout handling
- Cross-process locking and async-safe audit update design

## Dependency management

- Constraints-based dependency management
- Shared runtime constraints
- Separate Pydantic v1 and v2 runtime lockfiles
- Dedicated hash-pinned CI toolchain lockfile
- Pinned `pip`, `pip-tools`, and `pytest`
- Lockfile drift detection and regeneration verification
- Offline installation and artifact-parity validation

## Continuous integration

Validation coverage should include:

- Clean checkout and offline installation
- Lockfile drift and regeneration checks
- Repository requirements verification
- Workflow linting with actionlint
- Ubuntu, Windows, and macOS smoke validation
- Pip cache and wheelhouse integrity checks

## Testing

Planned coverage includes:

- Audit-history preservation and atomic writes
- Serialization failure cleanup
- Cross-process updates and lock recovery
- Strict retry, timeout, and malformed-payload validation
- Exponential backoff and retry exhaustion
- Retry metadata generation

## Documentation

- Architecture specification
- Interface contract specification
- Artifact parity policy
- Lockfile regeneration guide
- CI validation guide
- Repository requirements guide

## Known limitations

The following are intentionally outside v0.1.0:

- Galaxy Zoo DESI integration
- DESI schema verification
- Appendix D field mapping generation
- Handedness classifier implementation
- Mock-calibration pipeline
- HOD calibration
- Feasibility-analysis execution
- Power-analysis execution
- Scientific runtime validation

## Release criteria

v0.1.0 is complete once validation passes for:

- Clean checkout
- Offline installation
- Lockfile drift
- Repository requirements
- Workflow linting
- Audit tests
- Schema tests

## Roadmap

- **v0.2.0:** Scientific runtime integration
- **v0.3.0:** DESI catalog and data integration
- **v1.0.0:** Validated end-to-end TAU pipeline

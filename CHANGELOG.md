# Changelog

All notable changes to this repository are documented here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Example Co: a handbook profile, a brand, the sub-brand Example Pay, a design system, the
  Example Pay app that consumes the separate releases, and the Example Field website with an
  embedded brand and design system. Each folder stands for one repository with its own licences
  and, where it releases something, its built release.
- `scripts/sync` (vendir directory sources on the bases' and the sibling folders' `dist/`),
  `scripts/build` (every release in dependency order) and `scripts/check-local`, the read-only
  integration test of the bases run by `scripts/check`.
- Dev shell: `jsonschema` for Python, librsvg, Node.js and vendir.
- Repository scaffold: dev shell, check gate, licences (REUSE), agent instructions.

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
  integration test of the bases run by `scripts/check`, which reads the findings object
  (`--json`) of every tool command and fails on any error or warning.
- Example Co on the extension model and the kit of the bases: a `repository.toml` in every
  repository, the kit applied with `handbook.py apply` (the handbook repository follows its own
  release), the own kit component `x-pr-checklist`, own area titles in English and German, the
  own brand profile `x-social`, a collection of icons, own rights of the `x-pattern` artwork, and
  the black and white variants or their `deviations` in every brand.
- Licences: `organisation.licence` and `organisation.copyright` of the handbook, `licence` and
  `copyright` of every brand and design system, `VERSION` as the one version source of the
  handbook and of the embedded releases (`website/design/VERSION`), and every `REUSE.toml` with
  `precedence = "closest"`.
- Dev shell: `jsonschema` for Python, librsvg, Node.js and vendir.
- The checks of the kit: the handbook has the own check `x-pr-template` (the copied pull request
  template keeps its section "Handbook", in every repository with code), and the audit runs it
  with the seed check `agents-entry` of handbook-base from the handbook's own release;
  `x-pr-template` checks its command line before it reads options and reports warnings, as its rule
  `AGT-3` is a `SHOULD` rule. `scripts/check-local` expects every check to pass where it applies,
  and to be listed as skipped where it does not, and runs `x-pr-template` by hand with wrong command
  lines.
- `x-pr-checklist` and `x-pr-template` implement `AGT-3` (follow the rules or list the deviation
  in `AGENTS.md`), which their template asks for, instead of `PRE-1` (precedence of sources).
- Repository scaffold: dev shell, check gate, licences (REUSE), agent instructions.

### Changed

- Example Co follows handbook-base 0.9.0, brand-base 0.5.1 and design-system-base 0.6.1; its
  exception of AGT-4 was reviewed against revision 6 of the rule.
- This repository follows the handbook of the project, vendored in `external/handbook/`: a
  declaration in `repository.toml`, the same check gate as the other repositories and Git hooks.
- Example Co follows the unreleased bases with the shared release tool `oc_publish.py` (decision 0035
  of the project handbook), the general licence texts in brand releases and the loosened emoji rules;
  `scripts/check-local` compares every shared tool with the one of common.

- Example Co follows the unreleased bases with the short agents' core, the command `update` and the
  smaller `css/tokens.css` (decision 0033 of the project handbook): its own area says when agents read
  it, and the exception of AGT-4 is reviewed against revision 3.

- Example Co follows the unreleased brand-base, design-system-base, handbook-base and common
  (decision 0032 of the project handbook: recommended logo variants, warnings instead of errors,
  `web.themeColor`, per-font licence texts, `out` and Terrazzo from Nix); its releases build
  unchanged, and the brands' `dist/` keep their bytes.
- Documentation: `README.md` follows the shared outline of the Open Conventions READMEs (run it,
  what it shows, how it is wired). It says that Example Co does not select the reference kit
  instead of announcing a base kit, names the six audited repositories and the checks the audit
  runs, and says how the CC0-1.0 kit files are licensed; the details of each folder live in the
  folder's `README.md`, what `scripts/check-local` checks in `AGENTS.md`, and the layout of one
  repository in the adoption skill of handbook-base, which the README links. The handbook's
  README names both core checks and rule `DOC-7`, the website's README its `repository.toml` with
  the deviations, and the comment of `x-pr-checklist` the `repository.toml` that holds them.

- Re-synced to the bases after decision 0031 of the project handbook: the vendored base
  releases ship `oc_tools.py` of common next to `oc_release.py`, and the handbook releases ship the
  handbook tool as `tools/handbook.py` with its package `tools/handbook_tool/`; the commands of
  Example Co are unchanged. `scripts/check-local` also checks that every vendored copy of
  `oc_tools.py` equals the one of common.
- Re-synced to the current bases and to `common` (decision 0026 of the project handbook): the
  vendored base releases ship `oc_release.py` and the schemas of common in `schemas/common/v1/`;
  `scripts/check-local` takes `../common/dist` into the read-only snapshot and checks that every
  vendored copy of `oc_release.py` equals the one of common. Every releasing folder has a
  `CHANGELOG.md` with its section `## [1.0.0]`, and the design systems name their `placement`
  instead of the old field `profile`, as the current bases require.
- Re-synced to the bases after their second pilot (decisions 0027 and 0028 of the project
  handbook): every brand has `focus-on-brand`, the same colour as its `focus`, which reaches
  3 : 1 against its brand fill, so `check` no longer warns; the Example Co brand has the own role
  `x-highlight` (`sun` behind highlighted words on light surfaces, `indigo` on dark ones, 4.5 : 1
  against `text`), which Example Pay sets to `jade` on dark surfaces; the brand repository sets
  the Git autonomy `edit` in `repository.toml`, stricter than the handbook's `branch` and so
  without a deviation; the releases carry the new overview page `docs/handbook.md` of the handbook
  and the preview page `preview/index.html` of each brand.
- The README is shorter and starts with the logo and what this repository shows; how Example Co is
  wired moved to `docs/wiring.md`. The logo is vendored from the release of `brand`, only for the
  README (decision 0034 of the project handbook).
- Built with common 0.6.0, handbook-base 0.10.0, brand-base 0.6.0 and design-system-base 0.7.0.
- The whole gate runs in CI, which clones the bases next to this repository first
  (`scripts/fetch-neighbours`).
- The integration test also finds a CSS variable that no release defines, a raw colour, a file from
  another site and a logo that is not the one its brand names for the purpose. The app names its logos
  in the page, so they show without JavaScript.
- Every `vendir.yml` says why its sources are folders and shows the Git source of a real repository.
- The exception for AGT-4 covers only pull requests from an agent or a member of Example Co, and says
  so where agents read it.
- The design systems check the contrast of every pair their pages use, and the switcher of the website
  shows the choice in forced colours too.

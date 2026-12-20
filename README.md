# examples

A fictional organisation, Example Co, that uses all three bases of Open Conventions. It serves as
a reference for adopters and as the integration test of the bases: if the examples build green,
the bases work together.

> Status: draft 0.1.0. Example Co consumes the bases' `dist/` folders from the sibling
> repositories until the bases are published.

## Example Co

Each folder in [`example-co/`](example-co/) stands for one repository of Example Co, with its own
`README.md`, `AGENTS.md`, `repository.toml` (name, kind, visibility), `LICENSES/` and
`REUSE.toml`, and a `VERSION` and built `dist/` where it releases something.

| Folder | Shows |
| --- | --- |
| [`handbook/`](example-co/handbook/) | A handbook profile with the overview page `docs/handbook.md` in its release: the licence of its own texts, packs `core` and `software`, parameters including `git_autonomy`, an amendment of the catalogue rule `DEP-1` in `amend/DEP-1.en.md` (vendored releases count as dependencies), the own rule `X-HW-1` in English and German in an own area with titles in both languages, the own kit component `x-pr-checklist` and the own check `x-pr-template`, which the audit runs in every repository with code, one exception from a `MUST` rule (agents merge text-only pull requests of the website); where decisions live, each README says (DOC-7), which is compliance, not a deviation |
| [`brand/`](example-co/brand/) | A separate brand: logo and symbol in colour, white and black, the own asset kind `x-pattern` with rights of its own (CC0-1.0), a collection of icons, the own platform profile `x-social` (avatar), favicon, maskable and monochrome icons, a link preview, light and dark contexts with the five brand roles, `focus-on-brand` and the own role `x-highlight` with its contrast pair, print values for one colour, a typeface that is not redistributed, the preview page of the release, and Git autonomy `edit` in `repository.toml`, stricter than the handbook's `branch` |
| [`brand-pay/`](example-co/brand-pay/) | The sub-brand Example Pay (`relation: sub`), pinned to the Example Co brand release, overriding only what differs (`x-highlight` in jade on dark surfaces) and naming the symbol variants it takes from its parent under `deviations` |
| [`design-system/`](example-co/design-system/) | A separate design system on the Example Co brand: primitives and semantic tokens, `colorScheme` light and dark, `contrast` standard and high, the own role `x-beta` listed in `extensions.md`, contrast pairs checked in every permutation, CSS, TypeScript and a catalogue page |
| [`app/`](example-co/app/) | The main path of an adopter: the Example Pay app vendors the separate releases of `brand-pay`, `design-system` and the handbook, uses `external/design-system/css/tokens.css` and picks its logos through `usage` in the brand manifest |
| [`website/`](example-co/website/) | The product page of Example Field with the profile "embedded": its own brand in `design/brand/` and design system in `design/` with one `design/VERSION`, built into `dist/brand/` and `dist/design-system/`, a decision record for that choice, its deviations from the handbook as `[[explanation]]` in `repository.toml`, and an [`index.html`](example-co/website/index.html) that switches light, dark and high contrast by attribute and by system setting |

Every repository, the handbook repository included, vendors the handbook release into
`external/handbook/` and applies its kit with `handbook.py apply` as its `repository.toml`
selects: the link of the agents' core to `.agents/handbook.md`, the agent skill
`review-deviations`, the decision-record template, and, in repositories of kind `code`, the base
EditorConfig and the own pull request template. All six are part of the audit.

The folders show the content of each repository, not a complete repository: the dev shell, CI and
the update bot (Renovate) of each come with the base kit later.

### Licences

Each folder carries the licence texts in `LICENSES/` and a `REUSE.toml` with paths relative to
itself and `precedence = "closest"`: texts, artwork, tokens and their builds are CC-BY-4.0, code
and configuration Apache-2.0. Every release in `dist/` and `external/` carries its own
`LICENSES/` and `REUSE.toml`, which stay in charge of its files; `apply` copies the licence texts
of the handbook release into each folder's `LICENSES/`. Moved into a repository of its own, a
folder stays REUSE-compliant as it is; `scripts/check-local` lints every folder on its own.

All names, artwork and texts are invented for this repository.

## Consumption

Each consuming folder pins what it uses in `vendir.yml` and `vendir.lock.yml`. Until the bases are
published, the sources are [vendir directory sources][vendir-directory]: the `dist/` of the bases
next to this repository (`../handbook-base/dist` and so on) and the `dist/` of the sibling folders
(for example `brand/dist` into `design-system/external/brand/`). Once a base is published, its
source becomes a `git` source pinned to a tag `vX.Y.Z`, which Renovate updates; an organisation
does the same for its own handbook, brand and design system.

Example Co does not vendor [common](https://github.com/openconventions/common), the repository of
the parts every base shares: each base vendors it and ships `tools/oc_release.py` and the schemas
of common in `schemas/common/v1/` in its own release, so the vendored bases are enough.
`scripts/check-local` also checks that every vendored copy of `oc_release.py` equals the one in
`../common/dist`.

[vendir-directory]: https://carvel.dev/vendir/docs/v0.46.x/vendir-spec/

## One repository instead of six

A small organisation can keep everything in one repository with the same files and tools:

- the handbook profile at the root (`handbook.toml`, `VERSION`, `exceptions.toml`, `rules/`),
  built into `dist/handbook/`, and `repository.toml` with `handbook_dir = "dist/handbook/"` and the
  same value for the parameter `handbook_dir`, so `apply` links the kit from there;
- the brand embedded in `design/brand/` and the design system in `design/` with one
  `design/VERSION`, built into `dist/brand/` and `dist/design-system/`, as in
  [`website/`](example-co/website/);
- the bases vendored into `external/` with one `vendir.yml`, and the site using `dist/`.

The audit then covers that one repository; nothing is vendored between repositories.

## Sync, build and check

Inside the dev shell (direnv or `nix develop`):

```sh
scripts/sync     # vendir sync in every folder, in dependency order
scripts/build    # builds every release in dependency order, syncing each folder first
scripts/check    # the gate, including scripts/check-local
```

`scripts/build` installs the pinned Terrazzo into `design-system/.ds-tools/` and
`website/design/.ds-tools/` the first time; that is the only step that needs network.

`scripts/check-local`, run by `scripts/check`, is the read-only integration test. It reads the
findings object (`--json`) of every tool command, fails on any error or warning, and checks that
every vendored release verifies against its manifest and equals the `dist/` it comes from, that
each tool's `check` passes and every `dist/` is up to date (`build --check`), that the kit is
applied in every repository (`apply --check`), that the audit of
Example Co passes with exactly the expected explanation and exception, that both pages use only
files their releases list, and that every repository is declared, links and reads the handbook and is
REUSE-compliant on its own. It writes nothing outside a temporary folder in this repository, which it
removes again, and needs no network once the `.ds-tools/` folders exist. The audit runs on
a fixed date so the result stays the same; a separate warning appears when the exception in the
handbook (until 2027-12-15) really expires within 60 days or has expired.

To look at a page, serve `example-co/website/` or `example-co/app/` (`python3 -m http.server`) and
open `index.html`.

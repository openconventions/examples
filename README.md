# examples

A fictional organisation, Example Co, that uses all three bases of Open Conventions. It serves as
a reference for adopters and as the integration test of the bases: if the examples build green,
the bases work together.

> Status: draft 0.1.0. Example Co consumes the bases' `dist/` folders from the sibling
> repositories until the bases are published.

## Example Co

Each folder in [`example-co/`](example-co/) stands for one repository of Example Co, with its own
`README.md`, `AGENTS.md`, `LICENSES/` and `REUSE.toml`, and a `VERSION` and built `dist/` where it
releases something.

| Folder | Shows |
| --- | --- |
| [`handbook/`](example-co/handbook/) | A handbook profile: packs `core` and `software`, parameters including `git_autonomy`, an amendment of the extensible rule `DEP-1` (vendored releases count as dependencies), the own rule `X-HW-1` in English and German mapped to its own area, one explanation for a `SHOULD` rule and one exception from a `MUST` rule (agents merge text-only pull requests of the website) |
| [`brand/`](example-co/brand/) | A separate brand: logo and symbol in colour and white, the own asset kind `x-pattern`, favicon, maskable and monochrome icons, a link preview, light and dark contexts with the five brand roles, print values for one colour and a typeface that is not redistributed |
| [`brand-pay/`](example-co/brand-pay/) | The sub-brand Example Pay (`relation: sub`), pinned to the Example Co brand release, overriding only what differs |
| [`design-system/`](example-co/design-system/) | A separate design system on the Example Co brand: primitives and semantic tokens, `colorScheme` light and dark, `contrast` standard and high, the own role `x-beta`, contrast pairs checked in every permutation, CSS, TypeScript and a catalogue page |
| [`app/`](example-co/app/) | The main path of an adopter: the Example Pay app vendors the separate releases of `brand-pay`, `design-system` and the handbook, uses `external/design-system/css/tokens.css` and picks its logos through `usage` in the brand manifest |
| [`website/`](example-co/website/) | The product page of Example Field with the profile "embedded": its own brand in `design/brand/` and design system in `design/`, a decision record for that choice, its deviations from the handbook in `AGENTS.md`, and an [`index.html`](example-co/website/index.html) that switches light, dark and high contrast by attribute and by system setting |

Every repository vendors the handbook release into `external/handbook/` and links its agents'
core to `.agents/handbook.md`; the handbook repository links its own `dist/` instead and explains
that as a deviation from `AGT-3`. All six are part of the audit.

The folders show the content of each repository, not a complete repository: the dev shell, CI and
the update bot (Renovate) of each come with the base kit later.

### Licences

Each folder carries the licence texts in `LICENSES/` and a `REUSE.toml` with paths relative to
itself: texts, artwork, tokens and their builds are CC-BY-4.0, code and the code of the vendored
bases Apache-2.0. Moved into a repository of its own, a folder stays REUSE-compliant as it is;
`scripts/check-local` lints every folder on its own.

All names, artwork and texts are invented for this repository.

## Consumption

Each consuming folder pins what it uses in `vendir.yml` and `vendir.lock.yml`. Until the bases are
published, the sources are [vendir directory sources][vendir-directory]: the `dist/` of the bases
next to this repository (`../handbook-base/dist` and so on) and the `dist/` of the sibling folders
(for example `brand/dist` into `design-system/external/brand/`). Once a base is published, its
source becomes a `git` source pinned to a tag `vX.Y.Z`, which Renovate updates; an organisation
does the same for its own handbook, brand and design system.

[vendir-directory]: https://carvel.dev/vendir/docs/v0.46.x/vendir-spec/

## One repository instead of six

A small organisation can keep everything in one repository with the same files and tools:

- the handbook profile at the root (`handbook.toml`, `exceptions.toml`, `rules/`), built into
  `dist/handbook/`, with `.agents/handbook.md` linked to `dist/handbook/agents/handbook.md`;
- the brand embedded in `design/brand/` and the design system in `design/`, built into
  `dist/brand/` and `dist/design-system/`, as in [`website/`](example-co/website/);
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

`scripts/check-local`, run by `scripts/check`, is the read-only integration test. It checks that
every vendored release verifies against its manifest and equals the `dist/` it comes from, that
each tool's `check` passes and every `dist/` is up to date (`build --check`), that the audit of
Example Co passes with exactly the expected explanation and exception, that both pages use only
files their releases list, and that every repository links and reads the handbook and is
REUSE-compliant on its own. It writes nothing outside a temporary folder in this repository, which it
removes again, and needs no network once the `.ds-tools/` folders exist. The audit runs on
a fixed date so the result stays the same; a separate warning appears when the exception in the
handbook (until 2027-12-15) really expires within 60 days or has expired.

To look at a page, serve `example-co/website/` or `example-co/app/` (`python3 -m http.server`) and
open `index.html`.

# examples

Example Co, a fictional organisation that uses all three bases, for adopters who want to see the
result. Part of [Open Conventions][open-conventions]: shared, versioned conventions for handbooks,
brands and design systems.

> [!NOTE]
> Pre-release, draft 0.1.0. Nothing is published yet; links to other Open Conventions
> repositories work once they are.

Each folder of [`example-co/`](example-co/) stands for one repository of Example Co: its handbook,
its brands, its design system and two products. Every folder has its own `README.md`, `AGENTS.md`,
`repository.toml` (its declaration), `LICENSES/` and `REUSE.toml`, and a `VERSION` and a built
`dist/` where it releases something. The repository is also the integration test of the bases: if
the examples build green, the bases work together.

## Run it

You need: the Nix dev shell (direnv or `nix develop`), and the bases [handbook-base],
[brand-base], [design-system-base] and [common] in folders next to this one.

```sh
scripts/sync     # vendir sync in every folder, in dependency order
scripts/build    # builds every release in dependency order, syncing each folder first
scripts/check    # the gate, including the read-only integration test scripts/check-local
```

`scripts/build` installs the pinned Terrazzo into `design-system/.ds-tools/` and
`website/design/.ds-tools/` the first time; that is the only step that needs network. To look at a
page, serve `example-co/website/` or `example-co/app/` (`python3 -m http.server`) and open
`index.html`.

## What it shows

| Folder | Shows |
| --- | --- |
| [`handbook/`](example-co/handbook/) | A handbook profile: packs, parameters, an amendment, an own rule, an own kit component and check, one exception |
| [`brand/`](example-co/brand/) | A separate brand with own asset kind, icons, own platform profile, light and dark contexts and an own role |
| [`brand-pay/`](example-co/brand-pay/) | The sub-brand Example Pay, which overrides only what differs from its parent |
| [`design-system/`](example-co/design-system/) | A separate design system: light and dark, high contrast, an own role, CSS, TypeScript and a catalogue page |
| [`app/`](example-co/app/) | The main path of an adopter: a product that vendors the separate releases |
| [`website/`](example-co/website/) | A product with an embedded brand and design system, and its deviations from the handbook |

Each folder's `README.md` has the details. The folders show the content of each repository, not a
complete one: Example Co does not select the [reference kit][reference-kit] (the pack
`reference`), so no folder has a dev shell, CI or Renovate configuration. A small organisation can
keep everything in [one repository][one-repository] instead.

## How it is wired

Every repository, the handbook repository included, vendors the handbook release into
`external/handbook/` and applies its kit with `handbook.py apply`, as its `repository.toml`
selects:

- the link of the agents' core to `.agents/handbook.md`;
- the agent skill `review-deviations` and the decision-record template;
- in repositories of kind `code`, the base EditorConfig and the own pull request template.

All six repositories are part of the audit, which also runs the checks `agents-entry`,
`no-secret-files` and, where there is code, the own check `x-pr-template`.

Each consuming folder pins what it uses in `vendir.yml` and `vendir.lock.yml`. Until the bases are
published, these are [vendir directory sources][vendir-directory]: the `dist/` of the bases next to
this repository and of the sibling folders (for example `brand/dist` into
`design-system/external/brand/`); then each becomes a `git` source pinned to a tag `vX.Y.Z`, which
Renovate updates, as an organisation does for its own releases. Example Co does not vendor
[common]: each base ships what it needs of it in its own release.

Licences: in each folder, texts, artwork, tokens and their builds are CC-BY-4.0 and code and
configuration Apache-2.0, in a `REUSE.toml` with `precedence = "closest"`. Every release in `dist/`
and `external/` keeps its own `LICENSES/` and `REUSE.toml`, so the kit files that `apply` links stay
CC0-1.0, while a file it copies belongs to the folder; `apply` also copies the licence texts of the
handbook release, CC0-1.0 among them, into each folder's `LICENSES/`, so a folder moved into a
repository of its own stays REUSE-compliant as it is.

## Working on this repository

`scripts/check` is the gate, and `scripts/build` rebuilds every release after a change in a base
or a folder. What the integration test checks, and the rules for people and agents, are in
[AGENTS.md](AGENTS.md); how to contribute is in [CONTRIBUTING][contributing].

## Licence

Texts and artwork: CC BY 4.0. Code and configuration: Apache-2.0. All names, artwork and texts are
invented for this repository. See [`REUSE.toml`](REUSE.toml) and [`LICENSES/`](LICENSES/), and
those of each folder of `example-co/`.

[open-conventions]: https://github.com/openconventions
[common]: https://github.com/openconventions/common
[handbook-base]: https://github.com/openconventions/handbook-base
[brand-base]: https://github.com/openconventions/brand-base
[design-system-base]: https://github.com/openconventions/design-system-base
[contributing]: https://github.com/openconventions/.github/blob/main/CONTRIBUTING.md
[reference-kit]: https://github.com/openconventions/handbook-base/blob/main/spec/kit.md#catalogue-components
[one-repository]: https://github.com/openconventions/handbook-base/blob/main/skills/adopt-open-conventions/references/one-repository.md
[vendir-directory]: https://carvel.dev/vendir/docs/v0.46.x/vendir-spec/

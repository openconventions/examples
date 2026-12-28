# 🧭 How Example Co is wired

Each folder of [`example-co/`](../example-co/) shows the content of one repository. It has its own
`README.md`, `AGENTS.md`, `repository.toml` (its declaration), `LICENSES/` and `REUSE.toml`, and a
`VERSION` and a built `dist/` where it releases something.

The folders are not complete repositories: Example Co does not select the
[reference kit][reference-kit] (the pack `reference`), so none has a dev shell, CI or Renovate
configuration.

## 📚 The handbook in every repository

Every repository, the handbook repository included, vendors the handbook release into
`external/handbook/` and applies its kit with `handbook.py apply`, as its `repository.toml`
selects:

- the link of the agents' core to `.agents/handbook.md`;
- the agent skill `review-deviations`;
- in repositories of kind `code`, a copy of the base EditorConfig and of the own pull request template.

All six repositories are part of the audit, which also runs the checks `agents-entry`,
`external-releases`, `no-secret-files` and, where there is code, the own check `x-pr-template`.

## 📦 The releases

Each consuming folder names what it uses in `vendir.yml`. These are [vendir directory
sources][vendir-directory]: the `dist/` of the bases next to this repository and of the sibling
folders, for example `brand/dist` into `design-system/external/brand/`. So the examples test a base
before its release, and `vendir.lock.yml` holds neither a version nor an origin. An organisation uses
`git` sources pinned to a tag `vX.Y.Z` instead: the comment at the top of each `vendir.yml` shows
one, and the [`vendir.yml` of this repository](../vendir.yml) uses them.

Example Co makes no real releases. Its folders stay at `1.0.0` while their `dist/` changes with the
bases; a repository of your own raises `VERSION` with every release.

Example Co does not vendor [common]: each base ships what it needs of it in its own release.

`scripts/sync` runs `vendir sync` in every folder, in dependency order. `scripts/build` also builds
every release, and the first time installs the pinned Terrazzo into `design-system/.ds-tools/` and
`website/design/.ds-tools/`; that is the only step that needs network. `scripts/check` is the gate,
with the read-only integration test `scripts/check-local`; what it tests is in
[AGENTS.md](../AGENTS.md#the-integration-test).

## 📜 The licences

- In each folder, texts, artwork, tokens and their builds are CC-BY-4.0, code and configuration
  Apache-2.0, in a `REUSE.toml` with `precedence = "closest"`.
- Every release in `dist/` and `external/` keeps its own `LICENSES/` and `REUSE.toml`. So the kit
  files that `apply` links stay CC0-1.0, while a file it copies belongs to the folder.
- `apply` also copies the licence texts of the handbook release, CC0-1.0 among them, into each
  folder's `LICENSES/`. A folder moved into a repository of its own stays REUSE-compliant as it is.

[common]: https://github.com/openconventions/common
[reference-kit]: https://github.com/openconventions/handbook-base/blob/main/spec/kit.md#catalogue-components
[vendir-directory]: https://carvel.dev/vendir/docs/v0.46.x/vendir-spec/

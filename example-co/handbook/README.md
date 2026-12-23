# Example Co handbook

The handbook of the fictional Example Co, built with
[handbook-base](https://github.com/openconventions/handbook-base):

- [`handbook.toml`](handbook.toml): language `en`, the licence of the own texts
  (`organisation.licence`), the packs `core`, `agents` and `software`, the parameters
  `git_autonomy` and `private_dir`, and the own family
  `X-HW` mapped to the area `hardware` with a title in English and German. The version is in
  [`VERSION`](VERSION).
- [`rules/hw/`](rules/hw/): the own rule `X-HW-1` in English and German.
- [`amend/DEP-1.en.md`](amend/DEP-1.en.md): an amendment of the catalogue rule `DEP-1` (vendored
  releases count as dependencies, which every `vendir.yml` and `vendir.lock.yml` shows).
- [`exceptions.toml`](exceptions.toml): an exception from the `MUST` rule `AGT-4`, with every
  optional field: agents may merge text-only pull requests of the website, which publish at once.
- [`kit/x-pr-checklist/`](kit/x-pr-checklist/): an own kit component for rule `AGT-3`, a pull
  request template that asks whether a change follows the rules it touches or records its
  deviation in `repository.toml`, copied once into the repositories of kind `code`.
- [`kit/x-pr-template/`](kit/x-pr-template/): an own check for rule `AGT-3`, which the audit runs
  in every repository of kind `code`: the copied template still has its section "Handbook". As
  `AGT-3` is a `SHOULD` rule, it reports warnings. The checks `agents-entry`,
  `external-releases` and `no-secret-files` of handbook-base run in every repository as well.
- [`dist/`](dist/): the built release `example-co/handbook` with its overview page for people,
  [`dist/docs/handbook.md`](dist/docs/handbook.md), and its kit, which every repository
  vendors into `external/handbook/`, this one included, and links with `handbook.py apply`
  according to its `repository.toml`.

Decisions: the decisions of this repository are the profile and the deviations themselves,
recorded in `handbook.toml`, `exceptions.toml` and their history. Every repository's `README.md`
says where its decisions live (rule `DOC-7`); that is compliance, not a deviation.

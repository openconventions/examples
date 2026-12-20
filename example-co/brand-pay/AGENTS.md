# AGENTS.md – brand-pay

Read `.agents/handbook.md` first: it is the handbook of Example Co.

Example Pay, a sub-brand of Example Co: it pins the Example Co brand release in
`external/brand-example/` and overrides only what differs.

## Commands

- `vendir sync` – vendors brand-base, the parent brand and the handbook into `external/`.
- `python3 external/brand-base/tools/brand.py check .` – checks the brand and its parent.
- `python3 external/brand-base/tools/brand.py build .` – builds the release into `dist/`.

## Hard rules

- `parent.version` in `src/identity.json` equals the version of `external/brand-example/`.
- `dist/` and `external/` are generated; change `src/` and build again.

## Deviations from the handbook

The deviations of this repository from the handbook are recorded as `[[explanation]]` in
`repository.toml`; it has none of its own.

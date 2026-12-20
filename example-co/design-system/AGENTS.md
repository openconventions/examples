# AGENTS.md – design-system

Read `.agents/handbook.md` first: it is the handbook of Example Co.

The design system of Example Co on its brand release: tokens in `src/`, configuration in
`design-system.json`, built with design-system-base into `dist/`.

## Commands

- `vendir sync` – vendors design-system-base, the brand and the handbook into `external/`.
- `python3 external/design-system-base/tools/ds.py install .` – installs the pinned Terrazzo into
  `.ds-tools/` (needs network once).
- `python3 external/design-system-base/tools/ds.py check .` – checks names, modes and contrast.
- `python3 external/design-system-base/tools/ds.py build .` – builds the release into `dist/`.

## Hard rules

- Products read only semantic tokens; brand colours enter through `{color.role.*}` and
  `{color.palette.*}` of the vendored brand.
- An own role starts with `x-` and is listed in `extensions.md`.

## Deviations from the handbook

The deviations of this repository from the handbook are recorded as `[[explanation]]` in
`repository.toml`; it has none of its own.

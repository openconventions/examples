# AGENTS.md – brand

Read `.agents/handbook.md` first: it is the handbook of Example Co.

The brand of Example Co: SVG sources and tokens in `src/`, built with brand-base into `dist/`.

## Commands

- `vendir sync` – vendors brand-base and the handbook into `external/` as `vendir.yml` pins them.
- `python3 external/brand-base/tools/brand.py check .` – checks sources, tokens and contrast.
- `python3 external/brand-base/tools/brand.py build .` – builds the release into `dist/`.

## Hard rules

- `dist/` and `external/` are generated; change `src/`, `profiles/`, `VERSION`, `RIGHTS.md` or
  `LICENSES/` and build again.
- Artwork has no `<text>` elements; letters are paths.
- Git autonomy in this repository is `edit` (`repository.toml`), stricter than the handbook's
  `branch`: change files in the working tree and commit nothing; the design team reviews the
  changes and takes them over.

## Deviations from the handbook

The deviations of this repository from the handbook are recorded as `[[explanation]]` in
`repository.toml`; it has none of its own.

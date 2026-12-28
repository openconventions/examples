# AGENTS.md – website

Read `.agents/handbook.md` first: it is the handbook of Example Co.

The product page of Example Field, with its brand and design system embedded in `design/`
(profile "embedded"). `index.html` uses only the built files in `dist/`.

## Commands

- `vendir sync` – vendors brand-base, design-system-base and the handbook into `external/`.
- `python3 external/brand-base/tools/brand.py build .` – builds the embedded brand into `dist/brand/`.
- `python3 external/design-system-base/tools/ds.py install design` – installs the pinned Terrazzo
  into `design/.ds-tools/` (needs network once).
- `python3 external/design-system-base/tools/ds.py build design` – builds the embedded design system
  on `dist/brand/` into `dist/design-system/`.
- `python3 -m http.server` – serves the page on <http://localhost:8000/>.

## Hard rules

- Colours, spaces and type in `index.html` come from `--ds-*` variables, never raw values.
- Status is never shown by colour alone.
- Merge a pull request yourself only if it changes nothing but the texts of `index.html`, comes from
  an agent or a member of Example Co, and the preview check is green. A person merges every other
  one, and every one from outside: each merge publishes the page at once. The check runs on the
  platform and is not part of this example.

## Deviations from the handbook

The deviations of this repository from the handbook are recorded as `[[explanation]]` in
`repository.toml`; an exception of the organisation covers its deviation from the `MUST` rule
AGT-4 (`external/handbook/docs/deviations.md`).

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

## Deviations from the handbook

- AGT-4: Agents may merge a pull request that changes only the texts of `index.html` once the
  preview check is green, without a separate deploy order, although the hosting publishes every
  merge at once; the exception of the handbook covers this until 2027-12-15.
- GIT-1: Content edits come from the editor of the hosting, which writes its own commit messages.

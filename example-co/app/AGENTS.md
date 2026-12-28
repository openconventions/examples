# AGENTS.md – app

Read `.agents/handbook.md` first: it is the handbook of Example Co.

The web app of Example Pay. It builds nothing itself: it vendors the releases of the Example Pay
brand, the Example Co design system and the handbook into `external/` and uses them as they are.

## Commands

- `vendir sync` – vendors the releases into `external/` as `vendir.yml` pins them.
- `python3 -m http.server` – serves the app on <http://localhost:8000/>.

## Hard rules

- Colours, spaces and type come from `--ds-*` variables of `external/design-system/css/tokens.css`.
- Brand files are those that `usage` in `external/brand-pay/manifest.json` names. `data-usage` says
  for which purpose a logo is there; after an update of the brand, compare the paths.

## Deviations from the handbook

The deviations of this repository from the handbook are recorded as `[[explanation]]` in
`repository.toml`; it has none of its own.

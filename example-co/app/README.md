# Example Pay app

The payments overview of Example Pay, the sub-brand of the fictional Example Co. It shows the main
path of an adopter: a product that consumes the separate releases of its organisation instead of
building its own.

| Vendored in `external/` | Used for |
| --- | --- |
| `brand-pay/` | The logos, picked through `usage.onLight` and `usage.onDark` of its `manifest.json` |
| `design-system/` | `css/tokens.css`: light, dark and high contrast follow the system setting; the badge uses the own role `x-beta` |
| `handbook/` | The handbook, linked as `.agents/handbook.md` |

Example Pay shares the look of Example Co, so the app uses the Example Co design system; the jade
of the sub-brand appears in its logo only. Serve this folder (`python3 -m http.server`) and open
`index.html`.

Decisions: the app takes none of its own; they are recorded in the design system and in the
brand guidelines it uses.

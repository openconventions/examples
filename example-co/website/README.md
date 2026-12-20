# Example Field website

The product page of Example Field, a fictional product of Example Co. It shows the profile
"embedded" of brand-base and design-system-base: the product keeps its own brand and design system
inside its repository instead of consuming separate releases.

| Path | Content |
| --- | --- |
| [`design/brand/`](design/brand/) | The embedded brand: `identity.json`, `tokens.json` and its SVG sources |
| [`design/design-system.json`](design/design-system.json) | The embedded design system, with [`tokens.json`](design/tokens.json), [`field.resolver.json`](design/field.resolver.json) and its modes |
| [`design/VERSION`](design/VERSION) | The one version of both embedded releases |
| [`RIGHTS.md`](RIGHTS.md), [`LICENSES/`](LICENSES/) | Rights and licence texts of the embedded releases and of the repository |
| `dist/brand/`, `dist/design-system/` | The two built releases, where the tools build an embedded brand and design system by default |
| [`index.html`](index.html) | The page: light, dark and high contrast follow the system setting or the switcher, which sets `data-theme` and `data-contrast` |
| [`repository.toml`](repository.toml) | The declaration, with the repository's deviations from the handbook as `[[explanation]]` |
| [`AGENTS.md`](AGENTS.md) | Agent instructions, which say where the deviations are |

The guidelines of the Example Co brand apply to the embedded brand, with `clay` in place of
`indigo`, `apricot` as its text colour on dark surfaces and "Example Field" as alternative text.

The page has no build step of its own: serve this folder (`python3 -m http.server`) and open
`index.html`.

Decisions are recorded in [`docs/decisions/`](docs/decisions/), among them the choice of the
profile "embedded" (0001).

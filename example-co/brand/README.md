# Example Co brand

The brand of the fictional Example Co, a separate brand in a repository of its own, built with
[brand-base](https://github.com/openconventions/brand-base):

- [`src/identity.json`](src/identity.json): the horizontal logo and the symbol, each in colour and
  white and black, the own kind `x-pattern` on any surface (under CC0-1.0, so partners may use it
  freely, while the rest of the brand is CC-BY-4.0), a collection of icons in `src/icons/`, the
  web sources (favicon, app icon, maskable and
  monochrome icon, link preview) for the platform profile `web-2026` and the own profile
  [`profiles/x-social.json`](profiles/x-social.json) (the avatar of the social media accounts),
  and the typeface Example
  Grotesk, which is not redistributed and falls back to `system-ui`.
- [`src/tokens.json`](src/tokens.json): the palette, the contexts light and dark with the five
  brand roles, `focus-on-brand` (the same focus colour, checked against `indigo`), the own role
  `x-highlight` with its contrast pair (4.5 : 1 against `text`), and print values for the identity
  colour `indigo`.
- `licence` and `copyright` in the identity file, with the texts in [`LICENSES/`](LICENSES/);
  [`RIGHTS.md`](RIGHTS.md) and [`VERSION`](VERSION), copied into and used by the release, which
  carries its own `LICENSES/` and `REUSE.toml`.
- [`dist/`](dist/): the built release `example-co/brand`. Consumers find files through `usage` and
  `assets` in `dist/manifest.json`; `dist/preview/index.html` shows the release for people.
- [`repository.toml`](repository.toml): Git autonomy `edit`, stricter than the handbook's
  `branch`, because the design team reviews and takes over every change itself.

## Guidelines

- **Logo:** the horizontal logo in colour on light surfaces, in white on dark ones and in black
  where only one colour prints; the symbol alone where the space is square or smaller than the
  logo's minimum width of 120 px (30 mm). Keep half the height of the mark free on every side.
- **Colours:** `indigo` is the identity colour; text in it sits only on `paper`, on dark surfaces
  use `periwinkle`. `sun` appears in the pattern and, as `x-highlight`, behind highlighted words
  in slides and social images on light surfaces; on dark ones the highlight is `indigo`. Text on
  the highlight is `text`.
- **Type:** Example Grotesk, falling back to `system-ui`.
- **Misuse:** do not recolour, stretch, rotate or outline the logo, and do not place the colour
  logo on photos or on `indigo`.
- **Alternative text:** "Example Co" for the logo and the symbol.
- **Contact:** <brand@example.com>

Decisions: brand decisions are recorded in the brand guidelines, which the design team keeps
outside Git.

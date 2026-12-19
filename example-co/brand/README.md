# Example Co brand

The brand of the fictional Example Co, built with [brand-base](https://github.com/openconventions/brand-base):

- [`src/identity.json`](src/identity.json): the horizontal logo and the symbol, each in colour and
  white, the own kind `x-pattern` on any surface, the web sources (favicon, app icon, maskable and
  monochrome icon, link preview) for the platform profile `web-2026`, and the typeface Example
  Grotesk, which is not redistributed and falls back to `system-ui`.
- [`src/tokens.json`](src/tokens.json): the palette, the contexts light and dark with the five
  brand roles, and print values for the identity colour `indigo`.
- [`RIGHTS.md`](RIGHTS.md) and [`VERSION`](VERSION), copied into and used by the release.
- [`dist/`](dist/): the built release `example-co/brand`. Consumers find files through `usage` and
  `assets` in `dist/manifest.json`.

## Guidelines

- **Logo:** the horizontal logo in colour on light surfaces, in white on dark ones and in black
  where only one colour prints; the symbol alone where the space is square or smaller than the
  logo's minimum width of 120 px (30 mm). Keep half the height of the mark free on every side.
- **Colours:** `indigo` is the identity colour; text in it sits only on `paper`, on dark surfaces
  use `periwinkle`. `sun` appears only in the pattern.
- **Type:** Example Grotesk, falling back to `system-ui`.
- **Misuse:** do not recolour, stretch, rotate or outline the logo, and do not place the colour
  logo on photos or on `indigo`.
- **Alternative text:** "Example Co" for the logo and the symbol.
- **Contact:** <brand@example.com>

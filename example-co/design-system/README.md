# Example Co design system

The design system of the fictional Example Co, built with
[design-system-base](https://github.com/openconventions/design-system-base) on the Example Co
brand release in `external/brand/`:

- [`src/primitive.json`](src/primitive.json) and [`src/semantic.json`](src/semantic.json): the
  primitive and semantic tiers.
- [`src/example.resolver.json`](src/example.resolver.json): the modifiers `colorScheme`
  (`light`, `dark`) and `contrast` (`standard`, `high`), with the modes in
  [`src/modes/`](src/modes/).
- [`design-system.json`](design-system.json): the contrast pairs checked in all four
  permutations and the outputs JSON, contrast, CSS, TypeScript and the catalogue page.
- [`extensions.md`](extensions.md): the own role `x-beta`.
- [`dist/`](dist/): the built release `example-co/design-system`; open
  `dist/catalog/index.html` to see every role in every mode.

Reduced motion: products set every transition to `duration.instant` under
`prefers-reduced-motion: reduce`.

Decisions are recorded in [`docs/decisions/`](docs/decisions/).

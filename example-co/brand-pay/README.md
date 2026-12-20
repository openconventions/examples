# Example Pay brand

Example Pay is a sub-brand of the fictional Example Co (`relation: sub` in
[`src/identity.json`](src/identity.json)). It pins the Example Co brand release 1.0.0 in
`external/brand-example/` and inherits its palette, roles and typeface.
[`src/tokens.json`](src/tokens.json) holds only what differs: the colours `jade` and `jade-light`
and the roles `brand`, `brand-text` and, on dark surfaces, `x-highlight`. Its logo in colour, white
and black and its symbol keep the own slug `example-pay` and CSS prefix `exp`; the black and white
symbols are named under `deviations`, because Example Pay uses those of Example Co.
[`dist/`](dist/) is the built release `example-co/brand-pay`.

The [guidelines of Example Co](https://git.example.com/example-co/brand#guidelines) apply, with
`jade` in place of `indigo` and "Example Pay" as alternative text.

Decisions: the brand decisions of Example Pay are recorded in the brand guidelines of Example Co,
which the design team keeps outside Git.

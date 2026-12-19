# Example Pay brand

Example Pay is a sub-brand of the fictional Example Co (`relation: sub` in
[`src/identity.json`](src/identity.json)). It pins the Example Co brand release 1.0.0 in
`external/brand-example/` and inherits its palette, roles and typeface.
[`src/tokens.json`](src/tokens.json) holds only what differs: the colours `jade` and `jade-light`
and the roles `brand` and `brand-text`. Its own logo keeps its own slug `example-pay` and CSS
prefix `exp`. [`dist/`](dist/) is the built release `example-co/brand-pay`.

The [guidelines of Example Co](https://git.example.com/example-co/brand#guidelines) apply, with
`jade` in place of `indigo` and "Example Pay" as alternative text.

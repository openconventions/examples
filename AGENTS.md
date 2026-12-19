# AGENTS.md – examples

A fictional organisation that uses the three bases of Open Conventions; it is the integration test
of the bases.

## Commands

- `scripts/check` – the check gate inside the Nix dev shell, including `scripts/check-local`, the
  read-only integration test.
- `scripts/sync` – vendors the releases every folder of `example-co/` pins (vendir).
- `scripts/build` – syncs and builds every release of Example Co in dependency order; the first
  run installs Terrazzo into the design systems' `.ds-tools/` (network).

## Hard rules

- Everything is invented: never use real organisations, brands, people, logos or texts.
- The examples follow the bases exactly; a deviation in an example is always a documented,
  deliberate showcase of the deviation mechanism.
- `dist/` and `external/` are generated: change the sources, then run `scripts/build`.
- Commit, push and publish only on the operator's explicit instruction.

# AGENTS.md – examples

A fictional organisation that uses the three bases of Open Conventions; it is the integration test
of the bases.

Read `.agents/handbook.md` first: it is the handbook of the project, vendored in
`external/handbook/`. Before you change a convention, read the
[roadmap](https://github.com/openconventions/handbook/blob/main/docs/roadmap.md) and the
[decisions](https://github.com/openconventions/handbook/blob/main/docs/decisions/README.md) too.

@.agents/handbook.md

## Commands

- `scripts/check` – the check gate inside the Nix dev shell, including `scripts/check-local`, the
  read-only integration test.
- `scripts/sync` – vendors the releases every folder of `example-co/` pins (vendir).
- `scripts/build` – syncs and builds every release of Example Co in dependency order; the first
  run installs Terrazzo into the design systems' `.ds-tools/` (network).
- `scripts/fetch-neighbours` – clones the bases next to this repository where they are missing, and
  installs Terrazzo (network); the workflow `check` runs it before the gate.

## The integration test

`scripts/check-local`, run by `scripts/check`, is read-only. It reads the findings object
(`--json`) of every tool command and fails on any error or warning. It checks that:

- every vendored release verifies against its manifest and equals the `dist/` it comes from, and
  every vendored copy of a shared tool (`oc_*.py`) equals the one in `../common/dist`; the logo in
  `external/brand/` verifies as the selection in `vendir.yml`;
- each tool's `check` passes, every `dist/` is up to date (`build --check`) and the kit is applied
  in every repository (`apply --check`);
- the audit of Example Co passes with exactly the expected explanation and exception, and with the
  checks of the kit passed where they apply;
- both pages load only files their releases list, their CSS uses only variables that the design system
  defines and no raw colours, and every repository is declared, links and reads
  the handbook and is REUSE-compliant on its own (`reuse lint` in every folder).

It writes nothing outside a temporary folder in this repository, which it removes again, and needs
no network once the `.ds-tools/` folders exist. The audit runs on a fixed date so the result stays
the same; a separate warning appears when the exception in the handbook (until 2027-12-15) really
expires within 60 days or has expired.

## Hard rules

- Everything is invented: never use real organisations, brands, people, logos or texts.
- The examples follow the bases exactly; a deviation in an example is always a documented,
  deliberate showcase of the deviation mechanism.
- `vendir sync` copies the logo from a release of `brand` into `external/brand/`.
- `dist/` and `external/` are generated: change the sources, then run `scripts/build`.

## Deviations from the handbook

Deviations of this repository are in `repository.toml`.

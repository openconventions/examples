# AGENTS.md – handbook

Read `.agents/handbook.md` first: it is the handbook of Example Co, linked to the release this
repository builds.

The handbook of Example Co: its profile of the handbook-base catalogue. Every other repository of
Example Co vendors the release in `dist/` and follows it.

## Commands

- `vendir sync` – vendors handbook-base into `external/` as `vendir.yml` pins it.
- `python3 external/handbook-base/tools/handbook.py check .` – checks the profile.
- `python3 external/handbook-base/tools/handbook.py build . --out dist` – builds the release.
- The conformance report of Example Co, over this repository and its siblings:

  ```sh
  python3 external/handbook-base/tools/handbook.py audit . \
    . ../brand ../brand-pay ../design-system ../website ../app
  ```

## Hard rules

- `dist/` and `external/` are generated; change `handbook.toml`, `exceptions.toml` or `rules/`
  and build again.
- `VERSION` and `[release].version` in `handbook.toml` change together.
- A new exception names an approver role and expires at most twelve months after it is granted.

## Deviations from the handbook

- AGT-3: This repository builds the handbook release itself, so it reads it from `dist/` instead
  of pinning a vendored copy in `external/handbook/`.
- DOC-7: The decisions of this repository are the profile and the deviations themselves, recorded
  in `handbook.toml`, `exceptions.toml` and their history.

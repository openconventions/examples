# Example Co handbook

The handbook of the fictional Example Co, built with
[handbook-base](https://github.com/openconventions/handbook-base):

- [`handbook.toml`](handbook.toml): language `en`, the packs `core` and `software`, the parameters
  `git_autonomy` and `private_dir`, an addition to the extensible rule `DEP-1` (vendored releases
  count as dependencies, which every `vendir.yml` and `vendir.lock.yml` shows), and the own family
  `X-HW` mapped to the area `hardware`.
- [`rules/hw/`](rules/hw/): the own rule `X-HW-1` in English and German.
- [`exceptions.toml`](exceptions.toml): an explanation for the `SHOULD` rule `DOC-7` in the brand
  repositories and an exception from the `MUST` rule `AGT-4`: agents may merge text-only pull
  requests of the website, which publish at once.
- [`dist/`](dist/): the built release `example-co/handbook`, which the other repositories vendor
  into `external/handbook/`.

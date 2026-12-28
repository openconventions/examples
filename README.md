<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"
    srcset="external/brand/logo/svg/open-conventions-logo-horizontal-color-on-dark.svg">
  <img alt="Open Conventions" width="340"
    src="external/brand/logo/svg/open-conventions-logo-horizontal-color-on-light.svg">
</picture>

# examples

**Example Co, a fictional organisation that uses all three bases.**<br>
For everyone who wants to see the result before they start.

[What you see](#-what-you-see) ·
[Quick start](#-quick-start) ·
[How it is wired](docs/wiring.md) ·
[Open&nbsp;Conventions][open-conventions]

</div>

## 🌱 What you see

Each folder stands for one repository of Example Co.

| Folder | Shows |
| --- | --- |
| 📚&nbsp;[handbook](example-co/handbook/) | Packs, parameters, an own rule, an own check and one exception |
| 🎨&nbsp;[brand](example-co/brand/) | A brand with icons, light and dark, and an own platform profile |
| 🎨&nbsp;[brand-pay](example-co/brand-pay/) | A sub-brand that changes only what differs |
| 🧩&nbsp;[design-system](example-co/design-system/) | Light, dark and high contrast, as CSS and TypeScript |
| 📱&nbsp;[app](example-co/app/) | A product that uses the three releases; the usual way |
| 📱&nbsp;[website](example-co/website/) | A product with its brand and design system inside, and its deviations |

A small organisation can keep all of this in [one repository][one-repository].

## 🚀 Quick start

To read, open a folder: its `README.md` explains the details. To build everything, put
[handbook-base] v0.10.0, [brand-base] v0.6.0, [design-system-base] v0.7.0 and [common] v0.6.0 next to
this repository, the releases that this state was built with, and run in the Nix dev shell:

```sh
scripts/sync     # copies the releases each folder uses
scripts/build    # builds every release in order; needs network the first time
scripts/check    # checks the result
```

To see a page, serve `example-co/website/` or `example-co/app/` with `python3 -m http.server` and
open `index.html`.

## 🧭 How it works

Every folder keeps checked copies of the releases it uses and builds its own. If all of them are
green, the three bases work together, so this repository is also their integration test.
[How Example Co is wired](docs/wiring.md) explains who uses what.

## 🤝 Contribute

`scripts/check` is the gate. Run `scripts/build` after a change in a base or a folder. Start with
[how to contribute][contributing] and [AGENTS.md](AGENTS.md).

## 📜 Licence

Texts and artwork of Example Co: CC BY 4.0, all invented. Code and configuration: Apache-2.0. The
Open Conventions logo keeps [its own terms](LICENSES/LicenseRef-OpenConventions-Brand.txt). Details:
[`REUSE.toml`](REUSE.toml) and the one in each folder.

[open-conventions]: https://github.com/openconventions
[common]: https://github.com/openconventions/common
[handbook-base]: https://github.com/openconventions/handbook-base
[brand-base]: https://github.com/openconventions/brand-base
[design-system-base]: https://github.com/openconventions/design-system-base
[contributing]: https://github.com/openconventions/.github/blob/main/CONTRIBUTING.md
[one-repository]: https://github.com/openconventions/handbook-base/blob/main/skills/adopt-open-conventions/references/one-repository.md

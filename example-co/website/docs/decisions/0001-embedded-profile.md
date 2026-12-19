---
status: accepted
date: 2026-12-15
---

# Embedded brand and design system

## Context and problem statement

Example Field has its own look, and no other product of Example Co uses it.

## Considered options

- Separate repositories for the brand and the design system of Example Field
- The profile "embedded": both inside the website in `design/`

## Decision outcome

The profile "embedded": `design/brand/` and `design/design-system.json` are built with the same
tooling and checks into `dist/brand/` and `dist/design-system/`, which `index.html` uses.

### Consequences

One repository to change and release. When a second product needs the look of Example Field, the
brand and the design system move to repositories of their own.

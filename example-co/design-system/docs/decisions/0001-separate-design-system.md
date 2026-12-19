---
status: accepted
date: 2026-12-15
---

# A separate design system

## Context and problem statement

The Example Pay app and further products of Example Co share one look, built on the Example Co
brand.

## Considered options

- A design system embedded in each product
- One separate design system that products vendor

## Decision outcome

One separate design system in its own repository, released as `example-co/design-system` and
vendored by the products into `external/design-system/`.

### Consequences

Tokens change in one place; a product updates them by moving its pin. A product with a look of its
own, such as Example Field, embeds its own design system instead.

---
source: cairns/nix-man-development-data-modeling.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-development-data-modeling

> nix 2.35.6+jobserver (live) manual, development/data-modeling.md: Data Modeling Guidelines -- Nix consumes and produces JSON and attribute sets in a variety of contexts.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/development/data-modeling.md`
url: https://nix.dev/manual/nix/latest/development/data-modeling.html

# Data Modeling Guidelines

Nix consumes and produces JSON and attribute sets in a variety of contexts.
These guidelines ensure consistent practices for our interfaces, for ease of use, and so that experience in one part carries over to another.

For these guidelines, we will use JSON terminology, but they apply equally well to new attribute set interfaces (primops, etc.).
Note that these are guidelines first and foremost. Exceptions include:
- Feature testing: e.g., it is OK to do `builtins?frobnicate`.
- Compatibility: we generally do not change stable interfaces just to make them comply. New replacements can be added with care.

## Related cairns

- [[nix-reference]]

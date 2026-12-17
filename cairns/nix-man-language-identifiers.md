+++
name = "nix-man-language-identifiers"
description = "nix 2.35.6+jobserver (live) manual, language/identifiers.md: Identifiers -- An *identifier* is an ASCII character sequence that: - Starts with a letter (`a-z`, `A-Z`) or underscore (`_`) - Can contain any number of: - Letters (`a-z`,..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/language/identifiers.md`
url: https://nix.dev/manual/nix/latest/language/identifiers.html

# Identifiers

An *identifier* is an [ASCII](https://en.wikipedia.org/wiki/ASCII) character sequence that:
- Starts with a letter (`a-z`, `A-Z`) or underscore (`_`)
- Can contain any number of:
  - Letters (`a-z`, `A-Z`)
  - Digits (`0-9`)
  - Underscores (`_`)
  - Apostrophes (`'`)
  - Hyphens (`-`)
- Is not one of the [keywords](#keywords)

> **Syntax**
>
> *identifier* ~ `[A-Za-z_][A-Za-z0-9_'-]*`

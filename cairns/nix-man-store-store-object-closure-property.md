+++
name = "nix-man-store-store-object-closure-property"
description = "nix 2.35.6+jobserver (live) manual, store/store-object.md: Closure property -- A store can only contain a store object if it also contains all the store objects it refers to."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object.md`
url: https://nix.dev/manual/nix/latest/store/store-object.html

### Closure property

A store can only contain a store object if it also contains all the store objects it refers to.

> **Note**
>
> The "closure property" isn't meant to prohibit, for example, [lazy loading](https://en.wikipedia.org/wiki/Lazy_loading) of store objects.
> However, the "closure property" and immutability in conjunction imply that any such lazy loading ought to be deterministic.

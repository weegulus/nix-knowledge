+++
name = "nix-man-store-store-object-immutability"
description = "nix 2.35.6+jobserver (live) manual, store/store-object.md: Immutability -- Store objects are immutable: Once created, they do not change nor can any store object they reference be changed."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object.md`
url: https://nix.dev/manual/nix/latest/store/store-object.html

### Immutability

Store objects are [immutable](https://en.wikipedia.org/wiki/Immutable_object):
Once created, they do not change nor can any store object they reference be changed.

> **Note**
>
> Stores which support atomically deleting multiple store objects allow more flexibility while still upholding this property.

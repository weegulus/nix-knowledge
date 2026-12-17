+++
name = "nix-man-store-store-object-content-address-text-method-text"
description = "nix 2.35.6+jobserver (live) manual, store/store-object/content-address.md: Text { #method-text } -- This also uses the corresponding Flat method of file system object content addressing."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/store-object/content-address.md`
url: https://nix.dev/manual/nix/latest/store/store-object/content-address.html

### Text { #method-text }

This also uses the corresponding [Flat](../file-system-object/content-address.md#serial-flat) method of file system object content addressing.

References to other store objects are supported, but self-references are not.

This is the only store-object content-addressing method that is not named identically with a corresponding file system object method.
It is somewhat obscure, mainly used for "drv files"
(derivations serialized as store objects in their ["ATerm" file format](https://nix.dev/manual/nix/latest/protocols/derivation-aterm.html)).
Prefer another method if possible.

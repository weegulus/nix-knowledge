+++
name = "nix-builtin-derivationstrict"
description = "builtins.derivationStrict -- Constructs a store derivation from the attribute set `args` (c.f."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-derivationstrict"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.derivationStrict

`builtins.derivationStrict args` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes, undocumented (in `builtins`, not in the doc dump) |
| nix 2.36.0 | yes, undocumented (in `builtins`, not in the doc dump) |
| determinate 3.24.5-main.59ec5e4 | yes, undocumented (in `builtins`, not in the doc dump) |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixdram 2.36.0-4 | yes, undocumented (in `builtins`, not in the doc dump) |
| nixsuper 2.35.0pre-b327961 | yes, undocumented (in `builtins`, not in the doc dump) |

## doc (lix 2.95.4, lix 2.96.0)

Constructs a [store derivation](../glossary.md#gloss-store-derivation) from the attribute set `args`
(c.f. [derivation](#builtins-derivation). Unlike `derivation` the produced store derivation is placed
in the store *immediately* when this builtin is called, while `derivation` may defer placing store
derivations in the store until it is proven that they are used.

It then returns a new attrset with *only* the following attributes:

- `drvPath` containing the path of the store derivation;
- For each output of the derivation (`out`, `dev`, etc): an attribute named after that output containing the output path

> **Note**
>
> In contrast to [`builtins.derivation`](#builtins-derivation), this computes
> the derivation set in a fully *strict* manner, i.e. the values of the attributes
> directly computed, whereas using `builtins.derivation` will produce an attrset
> whose values will be evaluated when they are used at a later point.

## noogle

https://noogle.dev/f/builtins/derivationStrict/

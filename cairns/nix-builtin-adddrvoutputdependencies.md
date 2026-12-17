+++
name = "nix-builtin-adddrvoutputdependencies"
description = "builtins.addDrvOutputDependencies -- Create a copy of the given string where a single constant string context element is turned into a derivation deep string context element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-adddrvoutputdependencies", "lib-adddrvoutputdependencies", "lib-derivations-adddrvoutputdependencies"]
related = ["nix-reference", "nix-lib-derivations-adddrvoutputdependencies"]
status = "active"
verified = "2026-12-08"
+++

# builtins.addDrvOutputDependencies

`builtins.addDrvOutputDependencies s` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | yes |
| nix 2.36.0 | yes |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | yes |
| nixdram 2.36.0-4 | yes |
| nixsuper 2.35.0pre-b327961 | yes |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Create a copy of the given string where a single
[constant](https://nix.dev/manual/nix/latest/language/string-context.html#string-context-constant)
string context element is turned into a
[derivation deep](https://nix.dev/manual/nix/latest/language/string-context.html#string-context-element-derivation-deep)
string context element.

The store path that is the constant string context element should point to a valid derivation, and end in `.drv`.

The original string context element must not be empty or have multiple elements, and it must not have any other type of element other than a constant or derivation deep element.
The latter is supported so this function is idempotent.

This is the opposite of [`builtins.unsafeDiscardOutputDependency`](#builtins-unsafeDiscardOutputDependency).

## doc (lix 2.95.4, lix 2.96.0)

Create a copy of the given string where a single constant string context element is turned into a "derivation deep" string context element.

The store path that is the constant string context element should point to a valid derivation, and end in `.drv`.

The original string context element must not be empty or have multiple elements, and it must not have any other type of element other than a constant or derivation deep element.
The latter is supported so this function is idempotent.

This is the opposite of [`builtins.unsafeDiscardOutputDependency`](#builtins-unsafeDiscardOutputDependency).

## noogle

https://noogle.dev/f/builtins/addDrvOutputDependencies/

aliases: `lib.addDrvOutputDependencies`, `lib.derivations.addDrvOutputDependencies`

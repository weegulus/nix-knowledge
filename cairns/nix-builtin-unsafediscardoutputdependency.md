+++
name = "nix-builtin-unsafediscardoutputdependency"
description = "builtins.unsafeDiscardOutputDependency -- Create a copy of the given string where every derivation deep string context element is turned into a constant string context element."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-unsafediscardoutputdependency", "lib-derivations-unsafediscardoutputdependency", "lib-unsafediscardoutputdependency"]
related = ["nix-reference", "nix-lib-derivations-unsafediscardoutputdependency"]
status = "active"
verified = "2026-12-08"
+++

# builtins.unsafeDiscardOutputDependency

`builtins.unsafeDiscardOutputDependency s` -- function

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

Create a copy of the given string where every
[derivation deep](https://nix.dev/manual/nix/latest/language/string-context.html#string-context-element-derivation-deep)
string context element is turned into a
[constant](https://nix.dev/manual/nix/latest/language/string-context.html#string-context-constant)
string context element.

This is the opposite of [`builtins.addDrvOutputDependencies`](#builtins-addDrvOutputDependencies).

This is unsafe because it allows us to "forget" store objects we would have otherwise referred to with the string context,
whereas Nix normally tracks all dependencies consistently.
Safe operations "grow" but never "shrink" string contexts.
[`builtins.addDrvOutputDependencies`] in contrast is safe because "derivation deep" string context element always refers to the underlying derivation (among many more things).
Replacing a constant string context element with a "derivation deep" element is a safe operation that just enlargens the string context without forgetting anything.

[`builtins.addDrvOutputDependencies`]: #builtins-addDrvOutputDependencies

## doc (lix 2.95.4, lix 2.96.0)

Create a copy of the given string where every "derivation deep" string context element is turned into a constant string context element.

This is the opposite of [`builtins.addDrvOutputDependencies`](#builtins-addDrvOutputDependencies).

This is unsafe because it allows us to "forget" store objects we would have otherwise referred to with the string context,
whereas Nix normally tracks all dependencies consistently.
Safe operations "grow" but never "shrink" string contexts.
[`builtins.addDrvOutputDependencies`] in contrast is safe because "derivation deep" string context element always refers to the underlying derivation (among many more things).
Replacing a constant string context element with a "derivation deep" element is a safe operation that just enlargens the string context without forgetting anything.

[`builtins.addDrvOutputDependencies`]: #builtins-addDrvOutputDependencies

## noogle

https://noogle.dev/f/builtins/unsafeDiscardOutputDependency/

aliases: `lib.derivations.unsafeDiscardOutputDependency`, `lib.unsafeDiscardOutputDependency`

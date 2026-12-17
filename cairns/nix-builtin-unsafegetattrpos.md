+++
name = "nix-builtin-unsafegetattrpos"
description = "builtins.unsafeGetAttrPos -- `unsafeGetAttrPos` returns the position of the attribute named *s* from *set*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-unsafegetattrpos", "lib-debug-unsafegetattrpos", "lib-unsafegetattrpos"]
related = ["nix-reference", "nix-lib-debug-unsafegetattrpos"]
status = "active"
verified = "2026-12-08"
+++

# builtins.unsafeGetAttrPos

`builtins.unsafeGetAttrPos s set` -- function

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

`unsafeGetAttrPos` returns the position of the attribute named *s*
from *set*. This is used by Nixpkgs to provide location information
in error messages.

## doc (lix 2.95.4, lix 2.96.0)

`unsafeGetAttrPos` returns the position of the original definition (possibly
before operations like set merges) of the attribute named *s* from *attrset*.

If the position couldn't be determined (for example the set was produced by
builtin functions like `mapAttrs`), `null` will be returned instead, otherwise
a attrset will be returned, and it has the following attributes:

- `file` (string)
- `line` (number)
- `column` (number)

This is unsafe because it allows us to distinguish sets that compare equal but
are defined at different locations.

## noogle

https://noogle.dev/f/builtins/unsafeGetAttrPos/

aliases: `lib.debug.unsafeGetAttrPos`, `lib.unsafeGetAttrPos`

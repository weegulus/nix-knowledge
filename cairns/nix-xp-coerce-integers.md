+++
name = "nix-xp-coerce-integers"
description = "experimental feature coerce-integers -- Automatically coerces integer values used in string interpolation to strings."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-xp", "xp-coerce-integers"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# experimental feature: coerce-integers

enable with `experimental-features = coerce-integers` (or `extra-experimental-features`) in nix.conf.

## availability

| implementation | known feature |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | yes |
| lix 2.96.0 | yes |
| manix 2.37.0pre-5cc4538 | no |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | no |

## doc (lix 2.95.4, lix 2.96.0)

Automatically coerces integer values used in string interpolation to strings. This feature allows constructs like:

```nix
let
  version = 3;
in
  "v${version}"
```

to evaluate to:

```nix
"v3"
```

instead of producing a type error due to mismatched types in interpolation and hence requiring a call to `builtins.toString`.

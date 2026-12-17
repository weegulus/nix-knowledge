+++
name = "nix-builtin-tojson"
description = "builtins.toJSON -- Return a string containing a JSON representation of *e*."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-tojson", "lib-strings-tojson", "lib-tojson"]
related = ["nix-reference", "nix-lib-strings-tojson"]
status = "active"
verified = "2026-12-08"
+++

# builtins.toJSON

`builtins.toJSON e` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Return a string containing a JSON representation of *e*. Strings,
integers, floats, booleans, nulls and lists are mapped to their JSON
equivalents. Sets (except derivations) are represented as objects.
Derivations are translated to a JSON string containing the
derivation’s output path. Paths are copied to the store and
represented as a JSON string of the resulting store path.

## noogle

https://noogle.dev/f/builtins/toJSON/

aliases: `lib.strings.toJSON`, `lib.toJSON`

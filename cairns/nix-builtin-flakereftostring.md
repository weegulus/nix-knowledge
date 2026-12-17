+++
name = "nix-builtin-flakereftostring"
description = "builtins.flakeRefToString -- Convert a flake reference from attribute set format to URL format."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-flakereftostring", "lib-flakereftostring", "lib-flakes-flakereftostring"]
related = ["nix-reference", "nix-lib-flakes-flakereftostring"]
status = "active"
verified = "2026-12-08"
+++

# builtins.flakeRefToString

`builtins.flakeRefToString attrs` -- function

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | experimental, needs `flakes` |
| nix 2.36.0 | experimental, needs `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes |
| lix 2.95.4 | experimental, needs `flakes` |
| lix 2.96.0 | experimental, needs `flakes` |
| manix 2.37.0pre-5cc4538 | experimental, needs `flakes` |
| nixdram 2.36.0-4 | experimental, needs `flakes` |
| nixsuper 2.35.0pre-b327961 | experimental, needs `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, lix 2.95.4, lix 2.96.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Convert a flake reference from attribute set format to URL format.

For example:

```nix
builtins.flakeRefToString {
  dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github";
}
```

evaluates to

```nix
"github:NixOS/nixpkgs/23.05?dir=lib"
```

## noogle

https://noogle.dev/f/builtins/flakeRefToString/

aliases: `lib.flakeRefToString`, `lib.flakes.flakeRefToString`

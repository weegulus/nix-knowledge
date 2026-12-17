+++
name = "nix-builtin-parseflakeref"
description = "builtins.parseFlakeRef -- Parse a flake reference, and return its exploded form."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-parseflakeref", "lib-flakes-parseflakeref", "lib-parseflakeref"]
related = ["nix-reference", "nix-lib-flakes-parseflakeref"]
status = "active"
verified = "2026-12-08"
+++

# builtins.parseFlakeRef

`builtins.parseFlakeRef flake-ref` -- function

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

Parse a flake reference, and return its exploded form.

For example:

```nix
builtins.parseFlakeRef "github:NixOS/nixpkgs/23.05?dir=lib"
```

evaluates to:

```nix
{ dir = "lib"; owner = "NixOS"; ref = "23.05"; repo = "nixpkgs"; type = "github"; }
```

## noogle

https://noogle.dev/f/builtins/parseFlakeRef/

aliases: `lib.flakes.parseFlakeRef`, `lib.parseFlakeRef`

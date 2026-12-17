+++
name = "nix-builtin-fromtoml"
description = "builtins.fromTOML -- Convert a TOML string to a Nix value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-fromtoml", "lib-fromtoml"]
related = ["nix-reference", "nix-lib-fromtoml"]
status = "active"
verified = "2026-12-08"
+++

# builtins.fromTOML

`builtins.fromTOML e` -- function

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

Convert a TOML string to a Nix value. For example,

```nix
builtins.fromTOML ''
  x=1
  s="a"
  [table]
  y=2
''
```

returns the value `{ s = "a"; table = { y = 2; }; x = 1; }`.

## noogle

https://noogle.dev/f/builtins/fromTOML/

aliases: `lib.fromTOML`

+++
name = "nix-builtin-getflake"
description = "builtins.getFlake -- Fetch a flake from a flake reference or a path, and return its output attributes and some metadata."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-builtin", "builtins-getflake"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# builtins.getFlake

`builtins.getFlake args` -- function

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

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Fetch a flake from a flake reference or a path, and return its output attributes and some metadata. For example:

```nix
(builtins.getFlake "nix/55bc52401966fbffa525c574c14f67b00bc4fb3a").packages.x86_64-linux.nix
```

Unless impure evaluation is allowed (`--impure`), the flake reference
must be "locked", e.g. contain a Git revision or content hash. An
example of an unlocked usage is:

```nix
(builtins.getFlake "github:edolstra/dwarffs").rev
```

## doc (lix 2.95.4, lix 2.96.0)

Fetch a flake from a flake reference, and return its output attributes and some metadata. For example:

```nix
(builtins.getFlake "nix/55bc52401966fbffa525c574c14f67b00bc4fb3a").packages.x86_64-linux.nix
```

Unless impure evaluation is allowed (`--impure`), the flake reference
must be "locked", e.g. contain a Git revision or content hash. An
example of an unlocked usage is:

```nix
(builtins.getFlake "github:edolstra/dwarffs").rev
```

## noogle

https://noogle.dev/f/builtins/getFlake/

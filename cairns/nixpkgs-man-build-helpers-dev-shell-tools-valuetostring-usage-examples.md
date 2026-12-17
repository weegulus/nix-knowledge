+++
name = "nixpkgs-man-build-helpers-dev-shell-tools-valuetostring-usage-examples"
description = "nixpkgs manual, build-helpers/dev-shell-tools.chapter.md: `valueToString` usage examples --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/dev-shell-tools.chapter.md`

## `valueToString` usage examples

```nix
devShellTools.valueToString (builtins.toFile "foo" "bar")
# => "/nix/store/...-foo"
```

```nix
devShellTools.valueToString false
# => ""
```

:::

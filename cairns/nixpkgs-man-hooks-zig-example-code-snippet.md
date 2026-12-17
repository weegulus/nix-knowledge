+++
name = "nixpkgs-man-hooks-zig-example-code-snippet"
description = "nixpkgs manual, hooks/zig.section.md: Example code snippet --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/zig.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#zig-example-code-snippet

## Example code snippet {#zig-example-code-snippet}

```nix
{
  lib,
  stdenv,
  zig,
}:

stdenv.mkDerivation {
  # . . .

  nativeBuildInputs = [ zig ];

  zigBuildFlags = [ "-Dman-pages=true" ];

  dontUseZigCheck = true;

  # . . .
}
```

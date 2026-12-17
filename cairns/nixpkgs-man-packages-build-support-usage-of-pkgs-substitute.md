+++
name = "nixpkgs-man-packages-build-support-usage-of-pkgs-substitute"
description = "nixpkgs manual, packages/build-support.md: Usage of `pkgs.substitute` -- In a build script, the line:"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/build-support.md`

# Usage of `pkgs.substitute`

In a build script, the line:

```bash
substitute $infile $outfile --replace-fail @foo@ ${lib.getExe foopkg}
```

is equivalent to:

```nix
{
  lib,
  substitute,
  foopkg,
}:
substitute {
  src = ./sourcefile.txt;
  substitutions = [
    "--replace"
    "@foo@"
    (lib.getExe foopkg)
  ];
}
```
:::

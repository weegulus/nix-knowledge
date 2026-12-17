---
source: cairns/nixpkgs-man-packages-build-support-usage-of-pkgs-substitute.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-build-support-usage-of-pkgs-substitute

> nixpkgs manual, packages/build-support.md: Usage of `pkgs.substitute` -- In a build script, the line:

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

## Related cairns

- [[nix-reference]]

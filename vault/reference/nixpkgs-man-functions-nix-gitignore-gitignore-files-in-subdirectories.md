---
source: cairns/nixpkgs-man-functions-nix-gitignore-gitignore-files-in-subdirectories.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-functions-nix-gitignore-gitignore-files-in-subdirectories

> nixpkgs manual, functions/nix-gitignore.section.md: gitignore files in subdirectories -- If you wish to use a filter that would search for .gitignore files in subdirectories, just like git does by default, use this function:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/functions/nix-gitignore.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-pkgs-nix-gitignore-usage-recursive

## gitignore files in subdirectories {#sec-pkgs-nix-gitignore-usage-recursive}

If you wish to use a filter that would search for .gitignore files in subdirectories, just like git does by default, use this function:

```nix
{
  # gitignoreFilterRecursiveSource = filter: patterns: root:
  # OR
  gitignoreRecursiveSource = gitignoreFilterSourcePure (_: _: true);
}
```

## Related cairns

- [[nix-reference]]

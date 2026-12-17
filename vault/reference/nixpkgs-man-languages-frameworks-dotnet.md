---
source: cairns/nixpkgs-man-languages-frameworks-dotnet.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-dotnet

> nixpkgs manual, languages-frameworks/dotnet.section.md: Local Development Workflow -- For local development, it's recommended to use nix-shell to create a dotnet environment:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/dotnet.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#local-development-workflow

## Local Development Workflow {#local-development-workflow}

For local development, it's recommended to use nix-shell to create a dotnet environment:

```nix
# shell.nix
with import <nixpkgs> { };

mkShell {
  name = "dotnet-env";
  packages = [ dotnet-sdk ];
}
```

## Related cairns

- [[nix-reference]]

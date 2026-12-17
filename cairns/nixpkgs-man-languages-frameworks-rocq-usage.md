+++
name = "nixpkgs-man-languages-frameworks-rocq-usage"
description = "nixpkgs manual, languages-frameworks/rocq.section.md: Usage -- Here is an example of creating a Rocq environment with specific packages."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rocq.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#coq-withPackages-usage

### Usage {#coq-withPackages-usage}

Here is an example of creating a Rocq environment with specific packages.

```nix
rocq-core.withPackages (
  ps: with ps; [
    mathcomp
    bignums
  ]
)
```

If you install the `vsrocq-language-server` or `rocq-lsp` server, make sure to list them as part of the above `rocq-core.withPackages` expression instead of installing them separately if you want them to find your Rocq packages.

For versions prior to Rocq 9.0, a similar `coq.withPackages` function is available.

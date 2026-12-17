---
source: cairns/nixpkgs-man-hooks-libglycin-example-code-snippet.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-libglycin-example-code-snippet

> nixpkgs manual, hooks/libglycin.section.md: Example code snippet --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/libglycin.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#libglycin-hooks-example-code-snippet

## Example code snippet {#libglycin-hooks-example-code-snippet}

```nix
{
  lib,
  rustPlatform,
  libglycin,
  glycin-loaders,
  wrapGAppsHook4,
}:

rustPlatform.buildRustPackage {
  # ...

  cargoHash = "...";

  nativeBuildInputs = [
    wrapGAppsHook4
    libglycin.patchVendorHook
  ];

  buildInputs = [
    libglycin.setupHook
    glycin-loaders
  ];

  # ...
}
```

## Related cairns

- [[nix-reference]]

---
source: cairns/nixos-man-development-importing-modules.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-importing-modules

> NixOS manual, development/importing-modules.section.md: Importing Modules -- Sometimes NixOS modules need to be used in configuration but exist outside of Nixpkgs.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/importing-modules.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-importing-modules

# Importing Modules {#sec-importing-modules}

Sometimes NixOS modules need to be used in configuration but exist
outside of Nixpkgs. These modules can be imported:

```nix
{
  config,
  lib,
  pkgs,
  ...
}:

{
  imports = [
    # Use a locally-available module definition in
    # ./example-module/default.nix
    ./example-module
  ];

  services.exampleModule.enable = true;
}
```

## Related cairns

- [[nix-reference]]

---
source: cairns/determinate-man-protocols-flake-schemas-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-flake-schemas-example

> determinate 3.24.5-main.59ec5e4 manual, protocols/flake-schemas.md: Example -- Here is a schema that checks that every element of the `nixosConfigurations` flake output evaluates and builds correctly (meaning that it has a `config.syste...

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/flake-schemas.md`

# Example

Here is a schema that checks that every element of the `nixosConfigurations` flake output evaluates and builds correctly (meaning that it has a `config.system.build.toplevel` attribute that yields a buildable derivation).

```nix
outputs = {
  schemas.nixosConfigurations = {
    version = 1;
    doc = ''
      The `nixosConfigurations` flake output defines NixOS system configurations.
    '';
    inventory = output: {
      children = builtins.mapAttrs (configName: machine:
        {
          what = "NixOS configuration";
          derivationAttrPath = [ "config" "system" "build" "toplevel" ];
        }) output;
    };
  };
};
```

## Related cairns

- [[nix-reference]]

---
source: cairns/nixos-man-development-settings-options-declaring-a-type-checked-settings-attribute.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-settings-options-declaring-a-type-checked-settings-attribute

> NixOS manual, development/settings-options.section.md: Declaring a type-checked `settings` attribute --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/settings-options.section.md`

### Declaring a type-checked `settings` attribute
```nix
{
  settings = lib.mkOption {
    type = lib.types.submodule {

      freeformType = settingsFormat.type;

      # Declare an option for the port such that the type is checked and this option
      # is shown in the manual.
      options.port = lib.mkOption {
        type = lib.types.port;
        default = 8080;
        description = ''
          Which port this service should listen on.
        '';
      };

    };
    default = { };
    description = ''
      Configuration for Foo, see
      <https://example.com/docs/foo>
      for supported values.
    '';
  };
}
```
:::

## Related cairns

- [[nix-reference]]

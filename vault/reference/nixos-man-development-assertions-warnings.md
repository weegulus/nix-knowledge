---
source: cairns/nixos-man-development-assertions-warnings.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-assertions-warnings

> NixOS manual, development/assertions.section.md: Warnings -- This is an example of using `warnings`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/assertions.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-assertions-warnings

## Warnings {#sec-assertions-warnings}

This is an example of using `warnings`.

```nix
{ config, lib, ... }:
{
  config = lib.mkIf config.services.foo.enable {
    warnings =
      if config.services.foo.bar then
        [
          ''
            You have enabled the bar feature of the foo service.
                           This is known to cause some specific problems in certain situations.
          ''
        ]
      else
        [ ];
  };
}
```

## Related cairns

- [[nix-reference]]

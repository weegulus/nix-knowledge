---
source: cairns/nixos-man-development-option-def-delaying-conditionals.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-option-def-delaying-conditionals

> NixOS manual, development/option-def.section.md: Delaying Conditionals -- If a set of option definitions is conditional on the value of another option, you may need to use `mkIf`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/option-def.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-option-definitions-delaying-conditionals

## Delaying Conditionals {#sec-option-definitions-delaying-conditionals}

If a set of option definitions is conditional on the value of another
option, you may need to use `mkIf`. Consider, for instance:

```nix
{
  config =
    if config.services.httpd.enable then
      {
        environment.systemPackages = [
          # ...
        ];
        # ...
      }
    else
      { };
}
```

This definition will cause Nix to fail with an "infinite recursion"
error. Why? Because the value of `config.services.httpd.enable` depends
on the value being constructed here. After all, you could also write the
clearly circular and contradictory:

```nix
{
  config =
    if config.services.httpd.enable then
      {
        services.httpd.enable = false;
      }
    else
      {
        services.httpd.enable = true;
      };
}
```

The solution is to write:

```nix
{
  config = mkIf config.services.httpd.enable {
    environment.systemPackages = [
      # ...
    ];
    # ...
  };
}
```

The special function `mkIf` causes the evaluation of the conditional to
be "pushed down" into the individual definitions, as if you had written:

```nix
{
  config = {
    environment.systemPackages =
      if config.services.httpd.enable then
        [
          # ...
        ]
      else
        [ ];
    # ...
  };
}
```

## Related cairns

- [[nix-reference]]

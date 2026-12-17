---
source: cairns/nixos-man-development-writing-modules-escaping-in-exec-directives.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-writing-modules-escaping-in-exec-directives

> NixOS manual, development/writing-modules.chapter.md: Escaping in Exec directives --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/writing-modules.chapter.md`

### Escaping in Exec directives
```nix
{
  config,
  pkgs,
  utils,
  ...
}:

let
  cfg = config.services.echo;
  echoAll = pkgs.writeScript "echo-all" ''
    #! ${pkgs.runtimeShell}
    for s in "$@"; do
      printf '%s\n' "$s"
    done
  '';
  args = [
    "a%Nything"
    "lang=\${LANG}"
    ";"
    "/bin/sh -c date"
  ];
in
{
  systemd.services.echo = {
    description = "Echo to the journal";
    wantedBy = [ "multi-user.target" ];
    serviceConfig.Type = "oneshot";
    serviceConfig.ExecStart = ''
      ${echoAll} ${utils.escapeSystemdExecArgs args}
    '';
  };
}
```
:::

## Related cairns

- [[nix-reference]]

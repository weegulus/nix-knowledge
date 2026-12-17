---
source: cairns/nixos-man-configuration-ssh.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-ssh

> NixOS manual, configuration/ssh.section.md: Secure Shell Access -- Secure shell (SSH) access to your machine can be enabled by setting:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/ssh.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-ssh

# Secure Shell Access {#sec-ssh}

Secure shell (SSH) access to your machine can be enabled by setting:

```nix
{ services.openssh.enable = true; }
```

By default, root logins using a password are disallowed. They can be
disabled entirely by setting
[](#opt-services.openssh.settings.PermitRootLogin) to `"no"`.

You can declaratively specify authorised public keys for a user
as follows:

```nix
{
  users.users.alice.openssh.authorizedKeys.keys = [ "ssh-ed25519 AAAAB3NzaC1kc3MAAACBAPIkGWVEt4..." ];
}
```

## Related cairns

- [[nix-reference]]

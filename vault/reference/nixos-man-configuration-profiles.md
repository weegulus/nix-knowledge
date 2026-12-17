---
source: cairns/nixos-man-configuration-profiles.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-configuration-profiles

> NixOS manual, configuration/profiles.chapter.md: Profiles -- In some cases, it may be desirable to take advantage of commonly-used, predefined configurations provided by nixpkgs, but different from those that come as d...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/configuration/profiles.chapter.md`
url: https://nixos.org/manual/nixos/unstable/#ch-profiles

# Profiles {#ch-profiles}

In some cases, it may be desirable to take advantage of commonly-used,
predefined configurations provided by nixpkgs, but different from those
that come as default. This is a role fulfilled by NixOS's Profiles,
which come as files living in `<nixpkgs/nixos/modules/profiles>`. That
is to say, expected usage is to add them to the imports list of your
`/etc/configuration.nix` as such:

```nix
{ imports = [ <nixpkgs/nixos/modules/profiles/profile-name.nix> ]; }
```

Even if some of these profiles seem only useful in the context of
install media, many are actually intended to be used in real installs.

What follows is a brief explanation of the purpose and use-case for each
profile. Detailing each option configured by each one is out of scope.

## Related cairns

- [[nix-reference]]

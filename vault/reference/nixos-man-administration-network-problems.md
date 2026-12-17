---
source: cairns/nixos-man-administration-network-problems.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-administration-network-problems

> NixOS manual, administration/network-problems.section.md: Network Problems -- Nix uses a so-called *binary cache* to optimise building a package from source into downloading it as a pre-built binary.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/administration/network-problems.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nix-network-issues

# Network Problems {#sec-nix-network-issues}

Nix uses a so-called *binary cache* to optimise building a package from
source into downloading it as a pre-built binary. That is, whenever a
command like `nixos-rebuild` needs a path in the Nix store, Nix will try
to download that path from the Internet rather than build it from
source. The default binary cache is `https://cache.nixos.org/`. If this
cache is unreachable, Nix operations may take a long time due to HTTP
connection timeouts. You can disable the use of the binary cache by
adding `--option use-binary-caches false`, e.g.

```ShellSession
# nixos-rebuild switch --option use-binary-caches false
```

If you have an alternative binary cache at your disposal, you can use it
instead:

```ShellSession
# nixos-rebuild switch --option binary-caches http://my-cache.example.org/
```

## Related cairns

- [[nix-reference]]

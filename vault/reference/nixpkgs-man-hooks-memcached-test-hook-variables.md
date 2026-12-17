---
source: cairns/nixpkgs-man-hooks-memcached-test-hook-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-memcached-test-hook-variables

> nixpkgs manual, hooks/memcached-test-hook.section.md: Variables -- Bash-only variables: - `memcachedTestPort`: Port to use by Memcached.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/memcached-test-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-memcachedTestHook-variables

## Variables {#sec-memcachedTestHook-variables}

Bash-only variables:

 - `memcachedTestPort`: Port to use by Memcached. Defaults to `11211`

Example usage:

```nix
{ stdenv, memcachedTestHook }:
stdenv.mkDerivation {

  # ...

  nativeCheckInputs = [ memcachedTestHook ];

  preCheck = ''
    memcachedTestPort=1234;
  '';
}
```

## Related cairns

- [[nix-reference]]

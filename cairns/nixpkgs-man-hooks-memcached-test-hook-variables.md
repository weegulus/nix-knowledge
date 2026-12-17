+++
name = "nixpkgs-man-hooks-memcached-test-hook-variables"
description = "nixpkgs manual, hooks/memcached-test-hook.section.md: Variables -- Bash-only variables: - `memcachedTestPort`: Port to use by Memcached."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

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

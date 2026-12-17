+++
name = "nixpkgs-man-hooks-memcached-test-hook"
description = "nixpkgs manual, hooks/memcached-test-hook.section.md: `memcachedTestHook` -- This hook starts a Memcached server during `checkPhase`."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/memcached-test-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-memcachedTestHook

# `memcachedTestHook` {#sec-memcachedTestHook}

This hook starts a Memcached server during `checkPhase`. Example:

```nix
{ stdenv, memcachedTestHook }:
stdenv.mkDerivation {

  # ...

  nativeCheckInputs = [ memcachedTestHook ];
}
```

If you use a custom `checkPhase`, remember to add the `runHook` calls:
```nix
{
  checkPhase = ''
    runHook preCheck

    # ... your tests

    runHook postCheck
  '';
}
```

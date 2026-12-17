---
source: cairns/nixpkgs-man-hooks-redis-test-hook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-redis-test-hook

> nixpkgs manual, hooks/redis-test-hook.section.md: `redisTestHook` -- This hook starts a Redis server during `checkPhase`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/redis-test-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-redisTestHook

# `redisTestHook` {#sec-redisTestHook}

This hook starts a Redis server during `checkPhase`. Example:

```nix
{
  stdenv,
  redis,
  redisTestHook,
}:
stdenv.mkDerivation {

  # ...

  nativeCheckInputs = [ redisTestHook ];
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

## Related cairns

- [[nix-reference]]

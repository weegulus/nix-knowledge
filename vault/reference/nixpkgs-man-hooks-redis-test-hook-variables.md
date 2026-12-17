---
source: cairns/nixpkgs-man-hooks-redis-test-hook-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-redis-test-hook-variables

> nixpkgs manual, hooks/redis-test-hook.section.md: Variables -- The hook logic will read the following variables and set them to a default value if unset or empty.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/redis-test-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-redisTestHook-variables

## Variables {#sec-redisTestHook-variables}

The hook logic will read the following variables and set them to a default value if unset or empty.

Exported variables:

- `REDIS_SOCKET`: UNIX domain socket path

Bash-only variables:

- `redisTestPort`: Port to use by Redis. Defaults to `6379`

Example usage:

```nix
{
  stdenv,
  redis,
  redisTestHook,
}:
stdenv.mkDerivation {

  # ...

  nativeCheckInputs = [ redisTestHook ];

  preCheck = ''
    redisTestPort=6390;
  '';
}
```

## Related cairns

- [[nix-reference]]

---
source: cairns/nixpkgs-man-build-helpers-trivial-build-helpers-invocation-of-runcommandwith.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-trivial-build-helpers-invocation-of-runcommandwith

> nixpkgs manual, build-helpers/trivial-build-helpers.chapter.md: Invocation of `runCommandWith` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/trivial-build-helpers.chapter.md`

# Invocation of `runCommandWith`

```nix
runCommandWith
  {
    name = "example";
    derivationArgs.nativeBuildInputs = [ cowsay ];
  }
  ''
    cowsay > $out <<EOMOO
    'runCommandWith' is a bit cumbersome,
    so we have more ergonomic wrappers.
    EOMOO
  ''
```

:::

## Related cairns

- [[nix-reference]]

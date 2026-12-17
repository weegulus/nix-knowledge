---
source: cairns/nixpkgs-man-hooks-guileimportscheckhook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-guileimportscheckhook

> nixpkgs manual, hooks/guileImportsCheckHook.section.md: `guileImportsCheckHook` -- This hook checks if a guile package can be imported.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/guileImportsCheckHook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#guileImportsCheckHook

# `guileImportsCheckHook` {#guileImportsCheckHook}

This hook checks if a guile package can be imported. The hook is automatically
propagated by `guile`, so using it is as simple as:

```nix
{
  lib,
  stdenv,
  guile,
  # ...
}:

stdenv.mkDerivation (finalAttrs: {
  # ...

  nativeBuildInputs = [ guile ];

  guileImportsCheck = [
    "package"
  ];

  # ...
})
```

The `guileImportsCheckHook` package can also included manually in
`nativeBuildInputs` if one desires.

## Related cairns

- [[nix-reference]]

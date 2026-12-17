---
source: cairns/nixpkgs-man-hooks-pkgconfigcheckhook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-pkgconfigcheckhook

> nixpkgs manual, hooks/pkgConfigCheckHook.section.md: `pkgConfigCheckHook` -- This hook adds check to `preInstallCheckHooks` that validates a package's `pkg-config` module(s).

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/pkgConfigCheckHook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#pkgConfigCheckHook

# `pkgConfigCheckHook` {#pkgConfigCheckHook}

This hook adds check to [`preInstallCheckHooks`](#ssec-installCheck-phase) that validates a package's `pkg-config` module(s).

If this check fails, then the whole build will fail. A softer option is `testers.hasPkgConfigModules`.

Use it like this:

```nix
{
  doInstallCheck = true;
  nativeInstallCheckInputs = [ pkgConfigCheckHook ];
  pkgConfigModules = [
    "xyzlib"
    "abc"
  ];
}
```

The variables that this phase control are:

- `dontPkgConfigCheck`: Disable adding this hook to the [`preInstallCheckHooks`](#ssec-installCheck-phase).
- `dontPkgConfigCheckVersion`: Disable comparing the package's `.pc` version to its `$version` environment variable (passed by the derivation). Useful when upstream forgets to bump their `.pc` or uses a different version format.

This check searches all outputs `lib/pkgconfig` and `share/pkgconfig` directories for `.pc` files.

## Related cairns

- [[nix-reference]]

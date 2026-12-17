---
source: cairns/nixpkgs-man-hooks-writable-tmpdir-as-home-hook.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-writable-tmpdir-as-home-hook

> nixpkgs manual, hooks/writable-tmpdir-as-home-hook.section.md: writableTmpDirAsHomeHook -- This setup hook provides a writable home directory for packages that require it.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/writable-tmpdir-as-home-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#writableTmpDirAsHomeHook

# writableTmpDirAsHomeHook {#writableTmpDirAsHomeHook}

This setup hook provides a writable home directory for packages that require it.

To use, just add the hook to the `nativeBuildInputs` (or `nativeCheckInputs`, `nativeInstallCheckInputs`, etc.) of the package.

## Related cairns

- [[nix-reference]]

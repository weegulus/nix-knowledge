+++
name = "nixpkgs-man-hooks-writable-tmpdir-as-home-hook"
description = "nixpkgs manual, hooks/writable-tmpdir-as-home-hook.section.md: writableTmpDirAsHomeHook -- This setup hook provides a writable home directory for packages that require it."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/writable-tmpdir-as-home-hook.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#writableTmpDirAsHomeHook

# writableTmpDirAsHomeHook {#writableTmpDirAsHomeHook}

This setup hook provides a writable home directory for packages that require it.

To use, just add the hook to the `nativeBuildInputs` (or `nativeCheckInputs`, `nativeInstallCheckInputs`, etc.) of the package.

---
source: cairns/nixpkgs-man-packages-linux-overriding-the-kernel-derivation.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-linux-overriding-the-kernel-derivation

> nixpkgs manual, packages/linux.section.md: Overriding the kernel derivation -- Assuming you are using the kernel from `pkgs.linux_latest`:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/linux.section.md`

# Overriding the kernel derivation

Assuming you are using the kernel from `pkgs.linux_latest`:

```nix
pkgs.linux_latest.override {
  ignoreConfigErrors = true;
  autoModules = false;
  kernelPreferBuiltin = true;
  structuredExtraConfig = with lib.kernel; {
    DEBUG_KERNEL = yes;
    FRAME_POINTER = yes;
    KGDB = yes;
    KGDB_SERIAL_CONSOLE = yes;
    DEBUG_INFO = yes;
  };
}
```

:::

## Related cairns

- [[nix-reference]]

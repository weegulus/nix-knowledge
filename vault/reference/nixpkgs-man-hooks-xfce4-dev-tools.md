---
source: cairns/nixpkgs-man-hooks-xfce4-dev-tools.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-xfce4-dev-tools

> nixpkgs manual, hooks/xfce4-dev-tools.section.md: `xfce4-dev-tools` -- This setup hook adds an `xdtAutogenPhase` that runs `xdt-autogen` before configure.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/xfce4-dev-tools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#xfce4-dev-tools

# `xfce4-dev-tools` {#xfce4-dev-tools}

This setup hook adds an `xdtAutogenPhase` that runs `xdt-autogen` before configure.

Use this hook for Xfce packages that need `xdt-autogen` before configure.
Add `xfce4-dev-tools` to `nativeBuildInputs` to enable the phase.

```nix
{
  nativeBuildInputs = [ xfce4-dev-tools ];
}
```

[]{#dontUseXdtAutogenPhase} Disable this behavior by setting `dontUseXdtAutogenPhase` to `true`.

## Related cairns

- [[nix-reference]]

---
source: cairns/nixpkgs-man-languages-frameworks-gnome-updating-gnome-packages.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-gnome-updating-gnome-packages

> nixpkgs manual, languages-frameworks/gnome.section.md: Updating GNOME packages -- Most GNOME package offer `updateScript`, it is therefore possible to update to latest source tarball by running `nix-shell maintainers/scripts/update.nix --a...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/gnome.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-gnome-updating

## Updating GNOME packages {#ssec-gnome-updating}

Most GNOME package offer [`updateScript`](#var-passthru-updateScript), it is therefore possible to update to latest source tarball by running `nix-shell maintainers/scripts/update.nix --argstr package nautilus` or even en masse with `nix-shell maintainers/scripts/update.nix --argstr path gnome`. Read the package’s `NEWS` file to see what changed.

## Related cairns

- [[nix-reference]]

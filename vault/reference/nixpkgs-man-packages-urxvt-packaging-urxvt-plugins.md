---
source: cairns/nixpkgs-man-packages-urxvt-packaging-urxvt-plugins.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-urxvt-packaging-urxvt-plugins

> nixpkgs manual, packages/urxvt.section.md: Packaging urxvt plugins -- Urxvt plugins reside in `pkgs/applications/misc/rxvt-unicode-plugins`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/urxvt.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-urxvt-pkg

## Packaging urxvt plugins {#sec-urxvt-pkg}

Urxvt plugins reside in `pkgs/applications/misc/rxvt-unicode-plugins`. To add a new plugin, create an expression in a subdirectory and add the package to the set in `pkgs/applications/misc/rxvt-unicode-plugins/default.nix`.

A plugin can be any kind of derivation; the only requirement is that it should always install perl scripts in `$out/lib/urxvt/perl`. Look for existing plugins for examples.

If the plugin is itself a Perl package that needs to be imported from other plugins or scripts, add the following passthrough:

```nix
{ passthru.perlPackages = [ "self" ]; }
```

This will make the urxvt wrapper pick up the dependency and set up the Perl path accordingly.

## Related cairns

- [[nix-reference]]

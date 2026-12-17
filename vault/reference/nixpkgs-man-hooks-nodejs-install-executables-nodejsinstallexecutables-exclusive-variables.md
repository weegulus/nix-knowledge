---
source: cairns/nixpkgs-man-hooks-nodejs-install-executables-nodejsinstallexecutables-exclusive-variables.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-nodejs-install-executables-nodejsinstallexecutables-exclusive-variables

> nixpkgs manual, hooks/nodejs-install-executables.section.md: `nodejsInstallExecutables` Exclusive Variables -- `makeWrapperArgs` Flags to pass to the call to `makeWrapper`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/nodejs-install-executables.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#nodejs-install-executables-exclusive-variables

### `nodejsInstallExecutables` Exclusive Variables {#nodejs-install-executables-exclusive-variables}

#### `makeWrapperArgs` {#nodejs-install-executables-wrapper-args}

Flags to pass to the call to [`makeWrapper`](#fun-makeWrapper).
To avoid double-wrapping, this flag can also be accessed in Bash.

```nix
stdenv.mkDerivation (finalAttrs: {
  #...
  dontWrapGApps = true;

  postInstall = ''
    makeWrapperArgs+=("''${gappsWrapperArgs[@]}")
  '';
  #...
})
```

## Related cairns

- [[nix-reference]]

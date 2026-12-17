---
source: cairns/nixpkgs-man-build-helpers-special-mkprotonbinderivation-packaging-a-proton-release.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-mkprotonbinderivation-packaging-a-proton-release

> nixpkgs manual, build-helpers/special/mkprotonbinderivation.section.md: Packaging a Proton release --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/mkprotonbinderivation.section.md`

# Packaging a Proton release

```nix
{
  lib,
  mkProtonBinDerivation,
  proton-bin-update-script,
  fetchzip,
}:

mkProtonBinDerivation (finalAttrs: {
  pname = "proton-example-bin";
  version = "Proton-Example-1";
  steamDisplayName = "Proton-Example";

  variants = {
    "x86_64-linux" = {
      toolName = "${finalAttrs.version}-x86_64";
      src = fetchzip {
        url = "https://example.org/${finalAttrs.version}-x86_64.tar.gz";
        hash = "...";
      };
    };
  };

  passthru.updateScript = proton-bin-update-script {
    latestVersionCommand = ''
      curl -fsSL https://example.org/releases.json | jq -er '.[0].tag_name'
    '';
  };

  meta = {
    description = "Example Proton fork";
    license = lib.licenses.bsd3;
  };
})
```

:::

:::{.example #ex-pkgs-mkProtonBinDerivation-steamDisplayName}

## Related cairns

- [[nix-reference]]

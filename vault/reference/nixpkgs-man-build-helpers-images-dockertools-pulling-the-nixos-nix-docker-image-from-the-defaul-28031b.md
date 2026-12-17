---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-pulling-the-nixos-nix-docker-image-from-the-defaul-28031b.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-pulling-the-nixos-nix-docker-image-from-the-defaul-28031b

> nixpkgs manual, build-helpers/images/dockertools.section.md: Pulling the nixos/nix Docker image from the default registry -- This example pulls the `nixos/nix` image and saves it in the Nix store.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`

# Pulling the nixos/nix Docker image from the default registry

This example pulls the [`nixos/nix` image](https://hub.docker.com/r/nixos/nix) and saves it in the Nix store.

```nix
{ dockerTools }:
dockerTools.pullImage {
  imageName = "nixos/nix";
  imageDigest = "sha256:b8ea88f763f33dfda2317b55eeda3b1a4006692ee29e60ee54ccf6d07348c598";
  finalImageName = "nix";
  finalImageTag = "2.19.3";
  hash = "sha256-zRwlQs1FiKrvHPaf8vWOR/Tlp1C5eLn1d9pE4BZg3oA=";
}
```
:::

::: {.example #ex-dockerTools-pullImage-differentregistry}

## Related cairns

- [[nix-reference]]

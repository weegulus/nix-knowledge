---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-pulling-the-nixos-nix-docker-image-from-a-specific-3a62fd.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-pulling-the-nixos-nix-docker-image-from-a-specific-3a62fd

> nixpkgs manual, build-helpers/images/dockertools.section.md: Pulling the nixos/nix Docker image from a specific registry -- This example pulls the `coreos/etcd` image from the `quay.io` registry.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`

# Pulling the nixos/nix Docker image from a specific registry

This example pulls the [`coreos/etcd` image](https://quay.io/repository/coreos/etcd) from the `quay.io` registry.

```nix
{ dockerTools }:
dockerTools.pullImage {
  imageName = "quay.io/coreos/etcd";
  imageDigest = "sha256:24a23053f29266fb2731ebea27f915bb0fb2ae1ea87d42d890fe4e44f2e27c5d";
  finalImageName = "etcd";
  finalImageTag = "v3.5.11";
  hash = "sha256-Myw+85f2/EVRyMB3axECdmQ5eh9p1q77FWYKy8YpRWU=";
}
```
:::

::: {.example #ex-dockerTools-pullImage-nixprefetchdocker}

## Related cairns

- [[nix-reference]]

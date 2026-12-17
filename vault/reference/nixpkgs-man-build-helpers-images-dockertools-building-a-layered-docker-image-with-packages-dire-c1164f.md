---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-building-a-layered-docker-image-with-packages-dire-c1164f.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-building-a-layered-docker-image-with-packages-dire-c1164f

> nixpkgs manual, build-helpers/images/dockertools.section.md: Building a layered Docker image with packages directly in `config` -- The closure of `config` is automatically included in the generated image.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`

# Building a layered Docker image with packages directly in `config`

The closure of `config` is automatically included in the generated image.
The following package shows a more compact way to create the same output generated in [](#ex-dockerTools-streamLayeredImage-hello).

```nix
{
  dockerTools,
  hello,
  lib,
}:
dockerTools.streamLayeredImage {
  name = "hello";
  tag = "latest";
  config.Cmd = [ "${lib.getExe hello}" ];
}
```
:::

[]{#ssec-pkgs-dockerTools-fetchFromRegistry}

## Related cairns

- [[nix-reference]]

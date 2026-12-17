---
source: cairns/nixpkgs-man-build-helpers-special-fakenss-using-fakenss-with-dockertools-buildimage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-special-fakenss-using-fakenss-with-dockertools-buildimage

> nixpkgs manual, build-helpers/special/fakenss.section.md: Using `fakeNss` with `dockerTools.buildImage` -- This example shows how to use `fakeNss` as-is.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/special/fakenss.section.md`

# Using `fakeNss` with `dockerTools.buildImage`

This example shows how to use `fakeNss` as-is.
It is useful with functions in `dockerTools` to allow building Docker images that have the `/etc/passwd` and `/etc/group` files.
This example includes the `hello` binary in the image so it can do something besides just have the extra files.

```nix
{
  dockerTools,
  fakeNss,
  hello,
}:
dockerTools.buildImage {
  name = "image-with-passwd";
  tag = "latest";

  copyToRoot = [
    fakeNss
    hello
  ];

  config = {
    Cmd = [ "/bin/hello" ];
  };
}
```
:::

:::{.example #ex-fakeNss-overriding}

## Related cairns

- [[nix-reference]]

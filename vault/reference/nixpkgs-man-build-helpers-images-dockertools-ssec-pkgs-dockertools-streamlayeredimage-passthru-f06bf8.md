---
source: cairns/nixpkgs-man-build-helpers-images-dockertools-ssec-pkgs-dockertools-streamlayeredimage-passthru-f06bf8.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-build-helpers-images-dockertools-ssec-pkgs-dockertools-streamlayeredimage-passthru-f06bf8

> nixpkgs manual, build-helpers/images/dockertools.section.md: Passthru outputs -- `streamLayeredImage` also defines its own `passthru` attributes: `imageTag` (String) : The tag of the generated image.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/images/dockertools.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-pkgs-dockerTools-streamLayeredImage-passthru-outputs

### Passthru outputs {#ssec-pkgs-dockerTools-streamLayeredImage-passthru-outputs}

`streamLayeredImage` also defines its own [`passthru`](#chap-passthru) attributes:

`imageTag` (String)

: The tag of the generated image.
  This is useful if no tag was specified in the attributes of the argument to the function, because an automatic tag will be used instead.
  `imageTag` contains the value of the tag used in this case.

## Related cairns

- [[nix-reference]]

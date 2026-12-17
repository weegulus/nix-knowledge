---
source: cairns/nixpkgs-man-packages-nrfutil.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-nrfutil

> nixpkgs manual, packages/nrfutil.section.md: nrfutil -- nrfutil can be built with its installables as following:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/nrfutil.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-nrfutil

# nrfutil {#sec-nrfutil}

nrfutil can be built with its installables as following:

```nix
(nrfutil.withExtensions [
  "nrfutil-completion"
  "nrfutil-device"
  "nrfutil-trace"
])
```

Keep in mind that all installables might not be available for every supported platform.

## Related cairns

- [[nix-reference]]

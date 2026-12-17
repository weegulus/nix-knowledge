---
source: cairns/nixpkgs-man-languages-frameworks-python-how-to-enable-interpreter-optimizations.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-python-how-to-enable-interpreter-optimizations

> nixpkgs manual, languages-frameworks/python.section.md: How to enable interpreter optimizations? -- The Python interpreters are by default not built with optimizations enabled, because the builds are in that case not reproducible.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/python.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#optimizations

### How to enable interpreter optimizations? {#optimizations}

The Python interpreters are by default not built with optimizations enabled, because
the builds are in that case not reproducible. To enable optimizations, override the
interpreter of interest, e.g using

```nix
let
  pkgs = import ./. { };
  mypython = pkgs.python3.override {
    enableOptimizations = true;
    reproducibleBuild = false;
    self = mypython;
  };
in
mypython
```

## Related cairns

- [[nix-reference]]

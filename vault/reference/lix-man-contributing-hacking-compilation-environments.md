---
source: cairns/lix-man-contributing-hacking-compilation-environments.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-contributing-hacking-compilation-environments

> lix 2.96.0 manual, contributing/hacking.md: Compilation environments -- Lix can be compiled using multiple environments: - `stdenv`: default; - `clangStdenv`: force the use of `clang` compiler; To build with one of those environm...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/contributing/hacking.md`

## Compilation environments

Lix can be compiled using multiple environments:

- `stdenv`: default;
- `clangStdenv`: force the use of `clang` compiler;

To build with one of those environments, you can use

```console
$ nix build .#nix-clangStdenv
```

for <a id="nix-with-flakes">flake-enabled Nix</a>, or

```console
$ nix-build --attr nix-clangStdenv
```

for <a id="classic-nix">classic Nix</a>.

You can use any of the other supported environments in place of `nix-clangStdenv`.

## Related cairns

- [[nix-reference]]

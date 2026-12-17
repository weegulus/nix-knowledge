---
source: cairns/nixpkgs-man-languages-frameworks-go-proxyvendor.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-go-proxyvendor

> nixpkgs manual, languages-frameworks/go.section.md: `proxyVendor` -- If `true`, the intermediate fetcher downloads dependencies from the Go module proxy (using `go mod download`) instead of vendoring them.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/go.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#var-go-proxyVendor

### `proxyVendor` {#var-go-proxyVendor}

If `true`, the intermediate fetcher downloads dependencies from the
[Go module proxy](https://go.dev/ref/mod#module-proxy) (using `go mod download`) instead of vendoring them. The resulting
[module cache](https://go.dev/ref/mod#module-cache) is then passed to the final derivation.

This is useful if your code depends on C code and `go mod tidy` does not include the needed sources to build or
if any dependency has case-insensitive conflicts which will produce platform-dependent `vendorHash` checksums.
It may also be needed if the module targets language version 1.16 or earlier, since vendoring compiles all dependencies against language version 1.16 in this case.

Defaults to `false`.

## Related cairns

- [[nix-reference]]

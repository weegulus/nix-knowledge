---
source: cairns/nixpkgs-man-languages-frameworks-swift-packaging-with-fetchswiftpmdeps.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-packaging-with-fetchswiftpmdeps

> nixpkgs manual, languages-frameworks/swift.section.md: Packaging with `fetchSwiftPMDeps` -- Swift provides a fetcher that will download all of your dependencies, and the XCFramework and artifact bundle binary targets they declare, based on the `Pack...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-packaging-with-fetch-swiftpm-deps

### Packaging with `fetchSwiftPMDeps` {#ssec-swift-packaging-with-fetch-swiftpm-deps}

Swift provides a fetcher that will download all of your dependencies, and the XCFramework and artifact bundle binary targets they declare, based on the `Package.resolved` shipped by your package.
If your package does not ship one, you will have to generate it yourself and provide it with your package.
Otherwise, set `swiftpmDeps` as follows:

```nix
{
  swiftpmDeps = fetchSwiftPMDeps {
    inherit src;
    hash = "sha256-1KfyrQXE1HaO9WsuskzgiiEZxM/oelp40Jwzr8xJEL4=";
  };
}
```

The `src` attribute is required as is the `hash`.
The hash in most cases can be calculated using [`prefetch-swiftpm-deps`](#ssec-swiftpm-prefetch-dependencies).
The following optional attributes can also be used:

- `name`: Sets the name of the vendored dependencies fixed-output derivation.
  You can also use `pname` and `version` to set the `name`.
  This is often easier because you can inherit them from `finalAttrs`.
- `sourceRoot`: Sets the path where `Package.swift` and `Package.resolved` can be found if they are not in their default, top-level location.
- `patches`: Can be used to apply patches to your project before the dependencies are vendored.
  This is useful to update `Package.swift` or `Package.resolved`.
- `postPatch`: Can be used to perform extra steps after patching.
  You can copy a custom `Package.resolved` in `postPatch`.

## Related cairns

- [[nix-reference]]

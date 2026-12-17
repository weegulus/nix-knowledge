---
source: cairns/nixpkgs-man-languages-frameworks-rust-building-a-crate-with-an-absent-or-out-of-date-car-e91ee0.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-rust-building-a-crate-with-an-absent-or-out-of-date-car-e91ee0

> nixpkgs manual, languages-frameworks/rust.section.md: Building a crate with an absent or out-of-date Cargo.lock file -- `buildRustPackage` needs a `Cargo.lock` file to get all dependencies in the source code in a reproducible way.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/rust.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#building-a-crate-with-an-absent-or-out-of-date-cargo.lock-file

### Building a crate with an absent or out-of-date Cargo.lock file {#building-a-crate-with-an-absent-or-out-of-date-cargo.lock-file}

`buildRustPackage` needs a `Cargo.lock` file to get all dependencies in the
source code in a reproducible way. If it is missing or out of date, one can use
the `cargoPatches` attribute to update or add it.

```nix
rustPlatform.buildRustPackage {
  # ...
  cargoPatches = [
    # a patch file to add/update Cargo.lock in the source code
    ./add-Cargo.lock.patch
  ];
}
```

## Related cairns

- [[nix-reference]]

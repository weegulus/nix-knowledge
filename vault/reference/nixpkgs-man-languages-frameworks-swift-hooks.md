---
source: cairns/nixpkgs-man-languages-frameworks-swift-hooks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-hooks

> nixpkgs manual, languages-frameworks/swift.section.md: Hooks -- Swift provides the following hooks to automate builds and unpack dependencies: - `swiftpmHook`: Propagated by `swiftpm`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-hooks

## Hooks {#ssec-swift-hooks}

Swift provides the following hooks to automate builds and unpack dependencies:

- `swiftpmHook`: Propagated by `swiftpm`.
  Also propagates `swiftpmUnpackHook`.
  Provides build, install, and check phases. It also adds any dependencies found in `buildInputs` to `swiftpmFlags`.
- `swiftpmUnpackHook`: Sets up `workspace-state.json` and links vendored dependencies to the top-level `Packages` directory in the build environment.

Swift also provides a hook with the toolchain to replace rpath references to  the toolchain with references to the stdlib package.
This hook is used automatically by the `swift` package.
This avoids pulling the entire toolchain into the closure of your package.

## Related cairns

- [[nix-reference]]

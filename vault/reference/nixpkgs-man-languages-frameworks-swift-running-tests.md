---
source: cairns/nixpkgs-man-languages-frameworks-swift-running-tests.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-running-tests

> nixpkgs manual, languages-frameworks/swift.section.md: Running tests -- Including `swiftpm` in your `nativeBuildInputs` also provides a default `checkPhase`, but it must be enabled with:

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swiftpm-running-tests

### Running tests {#ssec-swiftpm-running-tests}

Including `swiftpm` in your `nativeBuildInputs` also provides a default `checkPhase`, but it must be enabled with:

```nix
{ doCheck = true; }
```

This essentially runs: `swift test -c release`

## Related cairns

- [[nix-reference]]

---
source: cairns/nixpkgs-man-languages-frameworks-swift-darwin-xcode-macros.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-darwin-xcode-macros

> nixpkgs manual, languages-frameworks/swift.section.md: `darwin.xcode-macros` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-macros-xcode-macros

### `darwin.xcode-macros` {#ssec-swift-macros-xcode-macros}
```nix
{
  # For `darwin.xcode-macros`
  buildPhase = ''
    runHook preBuild
    swiftc \
      -plugin-path ${darwin.xcode-macros}/lib/swift/host/plugins \
      *.swift \
      -o the_binary
    runHook postBuild
  '';
}
```

## Related cairns

- [[nix-reference]]

---
source: cairns/nixpkgs-man-languages-frameworks-swift-open-apple-macros.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-swift-open-apple-macros

> nixpkgs manual, languages-frameworks/swift.section.md: `open-apple-macros` --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/swift.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#ssec-swift-macros-open-apple-macros

### `open-apple-macros` {#ssec-swift-macros-open-apple-macros}
```nix
{
  buildPhase = ''
    runHook preBuild
    swiftc \
      -external-plugin-path ${open-apple-macros}/lib/swift/host/plugins#${open-apple-macros}/libexec/swift/plugins/OpenAppleMacrosServer \
      -disable-sandbox \
      *.swift \
      -o the_binary
    runHook postBuild
  '';
}
```

## Related cairns

- [[nix-reference]]

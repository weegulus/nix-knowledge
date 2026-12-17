---
source: cairns/nixpkgs-man-hooks-juce-example.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-juce-example

> nixpkgs manual, hooks/juce.section.md: Example --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/juce.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#juce-projucer-hook-example

## Example {#juce-projucer-hook-example}

```nix
{
  juce,
  stdenv,
}:
stdenv.mkDerivation {
  # ...
  nativeBuildInputs = [ juce.projucerHook ];

  jucerFile = "Microbiome.jucer";

  dontUseProjucerInstall = true;
  # ...
}
```

## Related cairns

- [[nix-reference]]

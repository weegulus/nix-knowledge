---
source: cairns/nixpkgs-man-hooks-juce.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-juce

> nixpkgs manual, hooks/juce.section.md: `juce.projucerHook` -- Projucer is a graphical project management utility and build system for the JUCE audio programming framework.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/juce.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#juce-projucer-hook

# `juce.projucerHook` {#juce-projucer-hook}

[Projucer](https://juce.com/tutorials/tutorial_new_projucer_project/) is a graphical project management utility and build system for the [JUCE](https://juce.com/) audio programming framework. It is available in nixpkgs under the `juce` package.

The `juce.projucerHook` setup hook overrides the configure and install phases. It is only supported on Linux and requires your project's `.jucer` file to contain a `LinuxMakefile` exporter.

## Related cairns

- [[nix-reference]]

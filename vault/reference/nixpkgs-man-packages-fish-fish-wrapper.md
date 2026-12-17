---
source: cairns/nixpkgs-man-packages-fish-fish-wrapper.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-fish-fish-wrapper

> nixpkgs manual, packages/fish.section.md: Fish wrapper -- The `wrapFish` package is a wrapper around Fish which can be used to create Fish shells initialized with some plugins as well as completions, configuration s...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/fish.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-fish-wrapper

## Fish wrapper {#sec-fish-wrapper}

The `wrapFish` package is a wrapper around Fish which can be used to create
Fish shells initialized with some plugins as well as completions, configuration
snippets and functions sourced from the given paths. This provides a convenient
way to test Fish plugins and scripts without having to alter the environment.

```nix
wrapFish {
  pluginPkgs = with fishPlugins; [
    pure
    foreign-env
  ];
  completionDirs = [ ];
  functionDirs = [ ];
  confDirs = [ "/path/to/some/fish/init/dir/" ];
}
```

## Related cairns

- [[nix-reference]]

+++
name = "nixpkgs-man-languages-frameworks-emscripten"
description = "nixpkgs manual, languages-frameworks/emscripten.section.md: Emscripten -- Emscripten: An LLVM-to-JavaScript Compiler If you want to work with `emcc`, `emconfigure` and `emmake` as you are used to from Ubuntu and similar distributions,"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/emscripten.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#emscripten

# Emscripten {#emscripten}

[Emscripten](https://github.com/kripken/emscripten): An LLVM-to-JavaScript Compiler

If you want to work with `emcc`, `emconfigure` and `emmake` as you are used to from Ubuntu and similar distributions,

```console
nix-shell -p emscripten
```

A few things to note:

* `export EMCC_DEBUG=2` is nice for debugging
* The build artifact cache in `~/.emscripten` sometimes creates issues and needs to be removed from time to time

---
source: cairns/nixpkgs-man-toolchains-llvm-building-packages-with-llvm.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-toolchains-llvm-building-packages-with-llvm

> nixpkgs manual, toolchains/llvm.chapter.md: Building packages with LLVM -- Nixpkgs supports two methods of compiling the world with LLVM.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/toolchains/llvm.chapter.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-building-packages-with-llvm

### Building packages with LLVM {#sec-building-packages-with-llvm}

Nixpkgs supports two methods of compiling the world with LLVM. One is via setting `useLLVM` in `crossSystem` while importing. This is the recommended way when cross compiling as it is more expressive. An example of doing `aarch64-linux` cross compilation from `x86_64-linux` with LLVM on the target is the following:

```nix
import <nixpkgs> {
  localSystem = {
    system = "x86_64-linux";
  };
  crossSystem = {
    useLLVM = true;
    linker = "lld";
  };
}
```

Note that we set `linker` to `lld`. This is because LLVM has its own linker, called "lld". By setting it, we use Clang and lld within this new instance of Nixpkgs. There is a shorthand method for building everything with LLVM: `pkgsLLVM`. This is easier to use with `nix-build` (or `nix build`):

```bash
nix-build -A pkgsLLVM.hello
```

This will compile the GNU hello package with LLVM and the lld linker like previously mentioned.

#### Using `clangStdenv` {#sec-building-packages-with-llvm-using-clang-stdenv}

Another simple way is to override the stdenv with `clangStdenv`. This causes a single package to be built with Clang. However, this `stdenv` does not override platform defaults to use compiler-rt, libc++, and libunwind. This is the preferred way to make a single package in Nixpkgs build with Clang. There are cases where just Clang isn't enough. For these situations, there is `libcxxStdenv`, which uses Clang with libc++ and compiler-rt.

## Related cairns

- [[nix-reference]]

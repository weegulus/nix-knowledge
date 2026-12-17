---
source: cairns/nix-vendored-source-traps.md
tags: [nix, derivation, submodules, patchelf, nix-ld, cp, sandbox, source-build]
type: reference
status: migrated
verified: 2026-08-22
---

# nix-vendored-source-traps

> Three traps that only appear once a hand-built source tree becomes a real derivation: GitHub tarballs ship submodule paths as EMPTY DIRS so cp -r nests everything one level down, --no-preserve=mode strips exec bits off vendored prebuilt binaries, and a vendored prebuilt ELF wants /lib64/ld-linux, which exists on a host only via nix-ld and not in the sandbox.

Measured on coreutils 9.11, 2026-08-22: the `cp -rT` semantics below were tested against an existing and a missing destination. The patchelf recipe is checked by running the result under `env -i`, so nix-ld cannot be quietly helping.

**The meta-lesson first:** a source tree hand-built in a `nix-shell` proves almost nothing about the same tree as a derivation. The shell build inherits the store's own file modes, the host's `/lib64` (which on a NixOS host with nix-ld enabled is nix-ld), and a writable working copy assembled with `git`. A derivation has none of that. All three traps below stay invisible through hand-builds and fire one after another on the first real `nix build`.

## 1. GitHub tarballs ship submodule paths as EMPTY DIRECTORIES

`fetchFromGitHub` without `fetchSubmodules` still gives you a **directory** at every submodule path; it is just empty. A path that is not a submodule is simply absent.

So `cp -r ${dep} source/lib/dep` copies **into** the existing empty directory and you get `lib/dep/<store-hash>-source/src/...`, one level too deep. Nothing errors. It surfaces later as a patch that cannot find its file (`can't find file to patch at input line 5`), or a cmake include that misses.

**Fix: `cp -rT`.** With an existing destination it fills it, with a missing destination it creates it. So one form covers every target and you do not have to know which paths the tarball happens to ship.

## 2. `--no-preserve=mode` strips exec bits off vendored prebuilt binaries

The usual reason to write `cp -r --no-preserve=mode` is to get writable files out of the read-only store. It also flattens every mode to the umask default, so `-r-xr-xr-x` becomes `0644`. A vendored tree that carries prebuilt tools (a shader compiler, a code generator) then fails mid-build with `sh: line 1: .../bin/tool: Permission denied`.

**126 is "found it, cannot execute it."** Not a missing file, not a bad path.

**Fix: drop `--no-preserve=mode` and `chmod -R u+w source` after the copies instead.** That keeps every exec bit and still gets write access for the patch phase. It is cheaper and more faithful than chmod-ing the one binary you happen to have noticed.

## 3. A vendored prebuilt ELF wants an interpreter the sandbox does not have

A prebuilt binary vendored in a source tree is linked against the FHS loader. Read it straight out of the ELF (`readelf -d`, `patchelf --print-interpreter`): `PT_INTERP` is `/lib64/ld-linux-x86-64.so.2`.

With nix-ld enabled, `/lib64/ld-linux-x86-64.so.2` **does** exist on the host, as a symlink to the nix-ld stub. That is why hand-builds work. **It does not exist inside a build sandbox**, so the same binary exits 127 there.

Fix: resolve every value from the same nixpkgs the derivation uses. Build the runpath with `lib.makeLibraryPath` over `stdenv.cc.cc.lib`, `zlib` and `glibc`. Then run `patchelf --set-interpreter` with `pkgs.stdenv.cc.bintools.dynamicLinker` plus `--set-rpath` with that runpath on the executable, and `patchelf --set-rpath` with the same runpath on each vendored `.so` it loads (they carry the same libc/libstdc++ dependencies and the sandbox has no search path to find them with).

If the tool finds its own libraries through `LD_LIBRARY_PATH` set by the project's build rules, no `$ORIGIN` rpath is needed for those.

**Prove it with `env -i`.** Running the patched binary with a fully scrubbed environment (plus only the `LD_LIBRARY_PATH` the build itself sets) is the only way to show nix-ld is not covering for you.

If the binary is build-time only, it never reaches the output closure and needs no runtime fixup. The alternative to patching a vendored blob is to swap in the nixpkgs package for the same tool, but that changes the tool version the project was validated against, so it is a bigger unknown than a few lines of patchelf unless the project supports it.

## Related cairns

- [[nix-add-fixed-has-no-gcroot]]

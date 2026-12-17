---
source: cairns/bun-standalone-nix.md
tags: [nix, bun, patchelf, rpath, prebuilt, derivation]
type: reference
status: migrated
verified: 2026-09-16
---

# bun-standalone-nix

> Packaging a bun build --compile single-file executable for nix: set the interpreter, never set an RPATH (it segfaults the binary), and dontStrip is mandatory.

A bun single-file executable (`bun build --compile`) is an ELF with the **entire app appended as a payload past the end of the ELF image**. It is not an ordinary prebuilt binary, and the usual patchelf recipe for prebuilt binaries (see [[nix-vendored-source-traps]]) will kill it.

Measured 2026-09-16: eight patchelf variants were run against a bun-compiled TUI release binary (`<app>-x86_64-linux.gz`, 101,364,936 bytes once decompressed). Three of them segfault (rc=139, reproduced 3x). The real derivation was then built twice, once with manual patchelf and once with `autoPatchelfHook`. Both outputs land with `rpath=[]` and run under `env -i`. The mechanism below the rpath boundary is explicitly not verified.

## The shape

```
PT_INTERP : /lib64/ld-linux-x86-64.so.2
DT_NEEDED : libc.so.6 ld-linux-x86-64.so.2 libpthread.so.0 libdl.so.2 libm.so.6
RPATH     : (none)
```

glibc and nothing else. bun statically links its own C++/zig runtime, so there is no libstdc++ and no libgcc_s. The app's native libs are inside the payload, not sidecar `.so` files.

## 1. `--set-rpath` segfaults it. `--set-interpreter` is fine.

This is the main finding. Eight variants, same binary, `--version` each time:

| what was patched | result |
|---|---|
| `--set-interpreter <nix glibc ld>` | **runs** |
| `--set-rpath <nix glibc>/lib` (alone) | **SIGSEGV** rc=139 |
| both, one patchelf call | **SIGSEGV** rc=139 |
| interpreter + `--set-rpath /nonexistent-dummy-path` | **runs** |
| interpreter + `--add-rpath /nonexistent-dummy-path` | **runs** |
| interpreter + rpath = a dir of *symlinks* to the same glibc .so files | **runs** |
| interpreter + rpath = a dir holding only `ld-linux-x86-64.so.2` | **runs** |
| the finished build output (rpath empty) + `--set-rpath <glibc>/lib` after the fact | **SIGSEGV** rc=139 |

So it is not the act of writing DT_RUNPATH, and it is not that the loader finds `ld-linux` through the rpath (both of those cases run). It is specifically resolving the real glibc lib directory through RUNPATH. Under `LD_DEBUG=libs` the crashing run resolves all five NEEDED entries and then dies **before `calling init`** -- still inside the loader, never reaching the program. The working run logs `calling init` for each lib and transfers control.

**The mechanism past that point is UNKNOWN.** What is established is the boundary: leave the rpath empty and the binary works.

## 2. Neither real build path trips it

Both of these produce `rpath=[]` and run identically:

- `dontPatchELF = true` + `patchelf --set-interpreter ${pkgs.stdenv.cc.bintools.dynamicLinker}`
- `autoPatchelfHook` with no `buildInputs`

autoPatchelfHook only writes an rpath entry for a NEEDED lib it had to go find. Everything here is satisfied by glibc's own ld default search path (which is that same glibc's `lib/`, because the interpreter is in it), so it appends nothing. **The explicit form is the safer choice** -- it states the constraint in the file, and it fails loudly with a missing-lib error if a future release gains a NEEDED lib, instead of silently writing the rpath that segfaults.

## 3. `dontStrip = true` is mandatory

stdenv's fixupPhase strips ELF executables by default. The payload lives past the ELF image; strip rewrites the file and takes the app with it. Same class of reason as `dontPatchELF`, different hook.

## 4. patchelf grows the file and that is fine

`--set-interpreter` took the file 101,364,936 -> 101,369,032 (+4096, a new PT_LOAD at the tail). The payload still resolved and the app still reported its version, so bun is **not** doing a naive "trailer at EOF" lookup. A size change does not imply corruption -- run the binary.

## The working recipe

The recipe that worked was a `pkgs.stdenvNoCC.mkDerivation` with these parts:

- `src` is the release `.gz` of the raw binary, with `dontUnpack = true`.
- `dontStrip = true`, because the bun payload rides in the tail of the ELF.
- `dontPatchELF = true`, because an RPATH segfaults it and the interpreter alone is safe.
- `nativeBuildInputs` of `makeWrapper` and `patchelf`.
- `installPhase` runs `gzip -cd $src > $out/bin/<name>` and `chmod +x`.
- `postFixup` runs `patchelf --set-interpreter ${pkgs.stdenv.cc.bintools.dynamicLinker} $out/bin/<name>`, then `wrapProgram` with `--suffix PATH` for the runtime dependencies.

## What did not have to be done

The reflex on a bun app that has no flake and is not in nixpkgs is to fight `bun.lock` -- a fixed-output derivation running `bun install`, or a lockfile converter such as `bun2nix`. **Check the releases page first.** Many projects ship `<app>-<arch>-linux.gz` per release plus a `.sha256` sidecar; that turns a bun-packaging problem into a fetchurl + patchelf problem. `gh api repos/<o>/<r>/releases` lists the assets.

Upstream's own sidecar is worth checking against the hash an updater such as nvfetcher computed. A match is free corroboration that the artifact nix pinned is the artifact upstream published.

## Related cairns

- [[nix-vendored-source-traps]]
- [[nh-os-test-writes-no-profile]]

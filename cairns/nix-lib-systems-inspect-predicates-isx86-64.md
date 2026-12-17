+++
name = "nix-lib-systems-inspect-predicates-isx86-64"
description = "lib.systems.inspect.predicates.isx86_64 -- isx86_64 lib.systems.inspect.predicates.isx86_64 Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-inspect-predicates-isx86-64", "lib-systems-inspect-predicates-is32bit", "lib-systems-inspect-predicates-is64bit", "lib-systems-inspect-predicates-isaarch", "lib-systems-inspect-predicates-isaarch32", "lib-systems-inspect-predicates-isaarch64", "lib-systems-inspect-predicates-isabielfv1", "lib-systems-inspect-predicates-isalpha", "lib-systems-inspect-predicates-isarc", "lib-systems-inspect-predicates-isavr", "lib-systems-inspect-predicates-isbsd", "lib-systems-inspect-predicates-isbigendian", "lib-systems-inspect-predicates-iscygwin", "lib-systems-inspect-predicates-isdarwin", "lib-systems-inspect-predicates-isec", "lib-systems-inspect-predicates-iseabi", "lib-systems-inspect-predicates-iself", "lib-systems-inspect-predicates-isfreebsd", "lib-systems-inspect-predicates-isgenode", "lib-systems-inspect-predicates-isghcjs", "lib-systems-inspect-predicates-isjavascript", "lib-systems-inspect-predicates-islinux", "lib-systems-inspect-predicates-islittleendian", "lib-systems-inspect-predicates-isloongarch64", "lib-systems-inspect-predicates-ism68k", "lib-systems-inspect-predicates-ismacos", "lib-systems-inspect-predicates-ismacho", "lib-systems-inspect-predicates-ismicroblaze", "lib-systems-inspect-predicates-ismingw", "lib-systems-inspect-predicates-ismips", "lib-systems-inspect-predicates-ismips32", "lib-systems-inspect-predicates-ismips64", "lib-systems-inspect-predicates-ismips64n32", "lib-systems-inspect-predicates-ismips64n64", "lib-systems-inspect-predicates-ismmix", "lib-systems-inspect-predicates-ismsp430", "lib-systems-inspect-predicates-ismsvc", "lib-systems-inspect-predicates-isnetbsd", "lib-systems-inspect-predicates-isnone", "lib-systems-inspect-predicates-isopenbsd", "lib-systems-inspect-predicates-isor1k", "lib-systems-inspect-predicates-ispe", "lib-systems-inspect-predicates-ispicolibc", "lib-systems-inspect-predicates-ispower", "lib-systems-inspect-predicates-ispower64", "lib-systems-inspect-predicates-isredox", "lib-systems-inspect-predicates-isriscv", "lib-systems-inspect-predicates-isriscv32", "lib-systems-inspect-predicates-isriscv64", "lib-systems-inspect-predicates-isrx", "lib-systems-inspect-predicates-iss390", "lib-systems-inspect-predicates-iss390x", "lib-systems-inspect-predicates-issh4", "lib-systems-inspect-predicates-issparc", "lib-systems-inspect-predicates-issparc64", "lib-systems-inspect-predicates-issunos", "lib-systems-inspect-predicates-isvc4", "lib-systems-inspect-predicates-iswasip1", "lib-systems-inspect-predicates-iswasm", "lib-systems-inspect-predicates-iswindows", "lib-systems-inspect-predicates-isi686", "lib-systems-inspect-predicates-isios", "lib-systems-inspect-predicates-isx86", "lib-systems-inspect-predicates-isx86-32"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.inspect.predicates.isx86_64

source: https://noogle.dev/f/lib/systems/inspect/predicates/isx86_64/ (fetched 2026-12-08T03:51:15Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.systems.inspect.predicates.is32bit`, `lib.systems.inspect.predicates.is64bit`, `lib.systems.inspect.predicates.isAarch`, `lib.systems.inspect.predicates.isAarch32`, `lib.systems.inspect.predicates.isAarch64`, `lib.systems.inspect.predicates.isAbiElfv1`, `lib.systems.inspect.predicates.isAlpha`, `lib.systems.inspect.predicates.isArc`, `lib.systems.inspect.predicates.isAvr`, `lib.systems.inspect.predicates.isBSD`, `lib.systems.inspect.predicates.isBigEndian`, `lib.systems.inspect.predicates.isCygwin`, `lib.systems.inspect.predicates.isDarwin`, `lib.systems.inspect.predicates.isEC`, `lib.systems.inspect.predicates.isEabi`, `lib.systems.inspect.predicates.isElf`, `lib.systems.inspect.predicates.isFreeBSD`, `lib.systems.inspect.predicates.isGenode`, `lib.systems.inspect.predicates.isGhcjs`, `lib.systems.inspect.predicates.isJavaScript`, `lib.systems.inspect.predicates.isLinux`, `lib.systems.inspect.predicates.isLittleEndian`, `lib.systems.inspect.predicates.isLoongArch64`, `lib.systems.inspect.predicates.isM68k`, `lib.systems.inspect.predicates.isMacOS`, `lib.systems.inspect.predicates.isMacho`, `lib.systems.inspect.predicates.isMicroBlaze`, `lib.systems.inspect.predicates.isMinGW`, `lib.systems.inspect.predicates.isMips`, `lib.systems.inspect.predicates.isMips32`, `lib.systems.inspect.predicates.isMips64`, `lib.systems.inspect.predicates.isMips64n32`, `lib.systems.inspect.predicates.isMips64n64`, `lib.systems.inspect.predicates.isMmix`, `lib.systems.inspect.predicates.isMsp430`, `lib.systems.inspect.predicates.isMsvc`, `lib.systems.inspect.predicates.isNetBSD`, `lib.systems.inspect.predicates.isNone`, `lib.systems.inspect.predicates.isOpenBSD`, `lib.systems.inspect.predicates.isOr1k`, `lib.systems.inspect.predicates.isPE`, `lib.systems.inspect.predicates.isPicolibc`, `lib.systems.inspect.predicates.isPower`, `lib.systems.inspect.predicates.isPower64`, `lib.systems.inspect.predicates.isRedox`, `lib.systems.inspect.predicates.isRiscV`, `lib.systems.inspect.predicates.isRiscV32`, `lib.systems.inspect.predicates.isRiscV64`, `lib.systems.inspect.predicates.isRx`, `lib.systems.inspect.predicates.isS390`, `lib.systems.inspect.predicates.isS390x`, `lib.systems.inspect.predicates.isSh4`, `lib.systems.inspect.predicates.isSparc`, `lib.systems.inspect.predicates.isSparc64`, `lib.systems.inspect.predicates.isSunOS`, `lib.systems.inspect.predicates.isVc4`, `lib.systems.inspect.predicates.isWasiP1`, `lib.systems.inspect.predicates.isWasm`, `lib.systems.inspect.predicates.isWindows`, `lib.systems.inspect.predicates.isi686`, `lib.systems.inspect.predicates.isiOS`, `lib.systems.inspect.predicates.isx86`, `lib.systems.inspect.predicates.isx86_32`

### isx86_64

## lib.systems.inspect.predicates.isx86_64

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.systems.inspect.predicates.is32bit
- lib.systems.inspect.predicates.is64bit
- lib.systems.inspect.predicates.isAarch
- lib.systems.inspect.predicates.isAarch32
- lib.systems.inspect.predicates.isAarch64
- lib.systems.inspect.predicates.isAbiElfv1
- lib.systems.inspect.predicates.isAlpha
- lib.systems.inspect.predicates.isArc
- lib.systems.inspect.predicates.isAvr
- lib.systems.inspect.predicates.isBSD
- lib.systems.inspect.predicates.isBigEndian
- lib.systems.inspect.predicates.isCygwin
- lib.systems.inspect.predicates.isDarwin
- lib.systems.inspect.predicates.isEC
- lib.systems.inspect.predicates.isEabi
- lib.systems.inspect.predicates.isElf
- lib.systems.inspect.predicates.isFreeBSD
- lib.systems.inspect.predicates.isGenode
- lib.systems.inspect.predicates.isGhcjs
- lib.systems.inspect.predicates.isJavaScript
- lib.systems.inspect.predicates.isLinux
- lib.systems.inspect.predicates.isLittleEndian
- lib.systems.inspect.predicates.isLoongArch64
- lib.systems.inspect.predicates.isM68k
- lib.systems.inspect.predicates.isMacOS
- lib.systems.inspect.predicates.isMacho
- lib.systems.inspect.predicates.isMicroBlaze
- lib.systems.inspect.predicates.isMinGW
- lib.systems.inspect.predicates.isMips
- lib.systems.inspect.predicates.isMips32
- lib.systems.inspect.predicates.isMips64
- lib.systems.inspect.predicates.isMips64n32
- lib.systems.inspect.predicates.isMips64n64
- lib.systems.inspect.predicates.isMmix
- lib.systems.inspect.predicates.isMsp430
- lib.systems.inspect.predicates.isMsvc
- lib.systems.inspect.predicates.isNetBSD
- lib.systems.inspect.predicates.isNone
- lib.systems.inspect.predicates.isOpenBSD
- lib.systems.inspect.predicates.isOr1k
- lib.systems.inspect.predicates.isPE
- lib.systems.inspect.predicates.isPicolibc
- lib.systems.inspect.predicates.isPower
- lib.systems.inspect.predicates.isPower64
- lib.systems.inspect.predicates.isRedox
- lib.systems.inspect.predicates.isRiscV
- lib.systems.inspect.predicates.isRiscV32
- lib.systems.inspect.predicates.isRiscV64
- lib.systems.inspect.predicates.isRx
- lib.systems.inspect.predicates.isS390
- lib.systems.inspect.predicates.isS390x
- lib.systems.inspect.predicates.isSh4
- lib.systems.inspect.predicates.isSparc
- lib.systems.inspect.predicates.isSparc64
- lib.systems.inspect.predicates.isSunOS
- lib.systems.inspect.predicates.isVc4
- lib.systems.inspect.predicates.isWasiP1
- lib.systems.inspect.predicates.isWasm
- lib.systems.inspect.predicates.isWindows
- lib.systems.inspect.predicates.isi686
- lib.systems.inspect.predicates.isiOS
- lib.systems.inspect.predicates.isx86
- lib.systems.inspect.predicates.isx86_32

### Implementation

The following is the current implementation of this function.

```
attrs:
        all (
          attr:
          attrs ? ${attr}
          && (
            let
              lhs = pattern.${attr};
              rhs = attrs.${attr};
            in
            lhs == rhs || matchAttrsUnchecked lhs rhs
          )
        ) names

```

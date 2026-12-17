+++
name = "nix-lib-systems-parse-gnunetbsddefaultexecformat"
description = "lib.systems.parse.gnuNetBSDDefaultExecFormat -- GNU build systems assume that older NetBSD architectures are using a.out."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-systems-parse-gnunetbsddefaultexecformat"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.systems.parse.gnuNetBSDDefaultExecFormat

source: https://noogle.dev/f/lib/systems/parse/gnuNetBSDDefaultExecFormat/ (fetched 2026-12-08T03:51:19Z, noogle's nixpkgs master, not the pin this reference was generated from)

### gnuNetBSDDefaultExecFormat

## lib.systems.parse.gnuNetBSDDefaultExecFormat

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

GNU build systems assume that older NetBSD architectures are using a.out.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
gnuNetBSDDefaultExecFormat =
    cpu:
    if
      cpu.bits == 32
      && (cpu.family == "arm" || cpu.family == "sparc" || cpu.family == "m68k" || cpu.family == "x86")
    then
      execFormats.aout
    else
      execFormats.elf;

```

+++
name = "nix-pkgs-vmtools-makeimagetestscript"
description = "pkgs.vmTools.makeImageTestScript -- Generate a script that can be used to run an interactive session in the given image."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-vmtools-makeimagetestscript"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.vmTools.makeImageTestScript

source: https://noogle.dev/f/pkgs/vmTools/makeImageTestScript/ (fetched 2026-12-08T04:11:33Z, noogle's nixpkgs master, not the pin this reference was generated from)

### makeImageTestScript

## pkgs.vmTools.makeImageTestScript

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Generate a script that can be used to run an interactive session in the given image.

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
makeImageTestScript =
    image:
    writeScript "image-test" ''
      #! ${bash}/bin/sh
      if test -z "$1"; then
        echo "Syntax: $0 <copy-on-write-temp-file>"
        exit 1
      fi
      diskImage="$1"
      if ! test -e "$diskImage"; then
        ${qemu}/bin/qemu-img create -b ${image}/disk-image.qcow2 -f qcow2 -F qcow2 "$diskImage"
      fi
      diskImage=$(${coreutils}/bin/realpath "$diskImage")
      export TMPDIR=$(mktemp -d)
      cd "$TMPDIR"
      export out=/dummy
      export stdenv=${stdenv}
      export origBuilder=
      export origArgs=
      mkdir xchg
      export > xchg/saved-env
      mountDisk=1
      # virtiofs needs the guest's memory to be shared with virtiofsd.
      QEMU_OPTS="-m 1024 -object memory-backend-memfd,id=mem,size=1024M,share=on -machine memory-backend=mem ''${QEMU_OPTS:-}"
      ${startVirtiofsd}
      ${qemuCommandLinux}
    '';

```

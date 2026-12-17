+++
name = "nixos-man-development-running-nixos-tests-interactively-reuse-vm-state"
description = "NixOS manual, development/running-nixos-tests-interactively.section.md: Reuse VM state -- You can re-use the VM states coming from a previous run by setting the `--keep-machine-state` flag."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/running-nixos-tests-interactively.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-reuse-vm-state

## Reuse VM state {#sec-nixos-test-reuse-vm-state}

You can re-use the VM states coming from a previous run by setting the
`--keep-machine-state` flag.

```ShellSession
$ ./result/bin/nixos-test-driver --keep-machine-state
```

The machine state is stored in the `$TMPDIR/vm-state-machinename`
directory.

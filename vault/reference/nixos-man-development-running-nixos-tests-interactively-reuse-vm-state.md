---
source: cairns/nixos-man-development-running-nixos-tests-interactively-reuse-vm-state.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-running-nixos-tests-interactively-reuse-vm-state

> NixOS manual, development/running-nixos-tests-interactively.section.md: Reuse VM state -- You can re-use the VM states coming from a previous run by setting the `--keep-machine-state` flag.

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

## Related cairns

- [[nix-reference]]

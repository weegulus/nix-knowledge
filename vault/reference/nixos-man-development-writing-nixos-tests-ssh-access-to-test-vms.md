---
source: cairns/nixos-man-development-writing-nixos-tests-ssh-access-to-test-vms.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-writing-nixos-tests-ssh-access-to-test-vms

> NixOS manual, development/writing-nixos-tests.section.md: SSH access to test VMs -- ::: {.note} For debugging with SSH access into the machines, it's recommended to try using the interactive driver with its SSH backdoor first.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/writing-nixos-tests.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-test-vm-ssh-access

### SSH access to test VMs {#sec-test-vm-ssh-access}

::: {.note}
For debugging with SSH access into the machines, it's recommended to try using
[the interactive driver](#sec-running-nixos-tests-interactively) with its
[SSH backdoor](#sec-nixos-test-ssh-access) first.

This feature is mostly intended to debug flaky test failures that aren't
reproducible elsewhere.
:::


If you set the [`sshBackdoor.enable`](#test-opt-sshBackdoor.enable) option,
QEMU virtual machines will open an SSH backdoor based on AF_VSOCK
(see [](#sec-nixos-test-ssh-access)).
Once you are in the sandbox shell, you can access the VMs (for example, `machine`)
with SSH over vsock:

```
bash# ssh -F ./ssh_config -o User=root vsock-mux//tmp/.../machine_host.socket
```

The socket paths are printed at the beginning of the test. See
[](#sec-nixos-test-ssh-access) for more context.

## Related cairns

- [[nix-reference]]

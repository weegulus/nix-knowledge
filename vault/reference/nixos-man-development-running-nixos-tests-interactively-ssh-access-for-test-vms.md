---
source: cairns/nixos-man-development-running-nixos-tests-interactively-ssh-access-for-test-vms.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-running-nixos-tests-interactively-ssh-access-for-test-vms

> NixOS manual, development/running-nixos-tests-interactively.section.md: SSH Access for test VMs -- An SSH-based backdoor to log into machines can be enabled with

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/running-nixos-tests-interactively.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-ssh-access

## SSH Access for test VMs {#sec-nixos-test-ssh-access}

An SSH-based backdoor to log into machines can be enabled with

```nix
{
  name = "…";
  nodes.machines = {
    # …
  };
  interactive.sshBackdoor.enable = true;
}
```

This creates a [vsock socket](https://man7.org/linux/man-pages/man7/vsock.7.html)
for each VM to log in with SSH. This configures root login with an empty password.

On the host-side a UNIX domain-socket is used with
[vhost-device-vsock](https://github.com/rust-vmm/vhost-device/blob/main/vhost-device-vsock/README.md).
That way, it's not necessary to assign system-wide unique vsock numbers.

```
$ ssh vsock-mux//tmp/path/to/host -o User=root
```

The socket paths are printed when starting the test driver:

```
Note: this requires systemd-ssh-proxy(1) to be enabled (default on NixOS 25.05 and newer).
    machine:  ssh -o User=root vsock-mux//tmp/tmpg1rp9nti/machine_host.socket
```

On non-NixOS systems you'll probably need to enable
the SSH config from {manpage}`systemd-ssh-proxy(1)` yourself.

During a test-run, it's possible to print the SSH commands again by running

```
In [2]: dump_machine_ssh()
SSH backdoor enabled, the machines can be accessed like this:
Note: this requires systemd-ssh-proxy(1) to be enabled (default on NixOS 25.05 and newer).
    machine:  ssh -o User=root vsock-mux//tmp/tmpg1rp9nti/machine_host.socket
```

## Related cairns

- [[nix-reference]]

---
source: cairns/nixos-man-development-running-nixos-tests-interactively-shell-access-to-vms-in-interactive-mode.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixos-man-development-running-nixos-tests-interactively-shell-access-to-vms-in-interactive-mode

> NixOS manual, development/running-nixos-tests-interactively.section.md: Shell access to VMs in interactive mode -- ::: {.warning} Using `shell_interact()` is deprecated.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/nixos/doc/manual/development/running-nixos-tests-interactively.section.md`
url: https://nixos.org/manual/nixos/unstable/#sec-nixos-test-shell-access

## Shell access to VMs in interactive mode {#sec-nixos-test-shell-access}

::: {.warning}
Using `shell_interact()` is deprecated. Use the
[interactive SSH backdoor](#sec-nixos-test-ssh-access) instead.
:::

The function `<yourmachine>.shell_interact()` grants access to a shell running
inside a virtual machine. To use it, replace `<yourmachine>` with the name of a
virtual machine defined in the test, for example: `machine.shell_interact()`.
Keep in mind that this shell may not display everything correctly as it is
running within an interactive Python REPL, and logging output from the virtual
machine may overwrite input and output from the guest shell:

```py
>>> machine.shell_interact()
machine: Terminal is ready (there is no initial prompt):
$ hostname
machine
```

As an alternative, you can proxy the guest shell to a local TCP server by first
starting a TCP server in a terminal using the command:

```ShellSession
$ socat 'READLINE,PROMPT=$ ' tcp-listen:4444,reuseaddr
```

In the terminal where the test driver is running, connect to this server by
using:

```py
>>> machine.shell_interact("tcp:127.0.0.1:4444")
```

Once the connection is established, you can enter commands in the socat terminal
where socat is running.

## Related cairns

- [[nix-reference]]

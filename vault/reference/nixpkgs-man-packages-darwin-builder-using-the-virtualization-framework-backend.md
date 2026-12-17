---
source: cairns/nixpkgs-man-packages-darwin-builder-using-the-virtualization-framework-backend.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-packages-darwin-builder-using-the-virtualization-framework-backend

> nixpkgs manual, packages/darwin-builder.section.md: Using the Virtualization.framework backend -- `darwin.linux-builder-vz` is a variant of `darwin.linux-builder` that runs the same NixOS guest on Apple's Virtualization.framework (via `pkgs.vzvm`) instead...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/packages/darwin-builder.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#sec-darwin-builder-vz

## Using the Virtualization.framework backend {#sec-darwin-builder-vz}

`darwin.linux-builder-vz` is a variant of `darwin.linux-builder` that runs the same
NixOS guest on Apple's Virtualization.framework (via `pkgs.vzvm`) instead of QEMU.
Instead of emulating x86_64, it exposes Rosetta to the guest, so `x86_64-linux`
builds are translated rather than emulated, which is substantially faster. It
requires an Apple silicon host (`aarch64-darwin`) running macOS 13 or newer, with
Rosetta installed:

```ShellSession
$ softwareupdate --install-rosetta --agree-to-license
```

The builder refuses to start when Rosetta is missing, rather than silently dropping
`x86_64-linux` support; set `virtualisation.vz.rosetta.enable = false` to run
without it.

It is a drop-in replacement: it listens on the same host port (31022) and presents
the same host key as the QEMU builder, so the `nix.conf` and SSH configuration
described above apply unchanged; only the transport behind the port changes, from
TCP forwarding to vsock. Since a single builder VM handles both architectures
through Rosetta, list both systems in your `builders` entry
(`aarch64-linux,x86_64-linux`), or with nix-darwin:

```nix
{
  nix.linux-builder = {
    enable = true;
    package = pkgs.darwin.linux-builder-vz;
    systems = [
      "aarch64-linux"
      "x86_64-linux"
    ];
  };
}
```

When switching an existing QEMU builder over, delete its data disk first (e.g.
`sudo rm /var/lib/linux-builder/nixos.qcow2`): the vz builder reuses the file name
but writes a raw image, and refuses to misread a genuine qcow2 left behind.

The guest runs on demand: it boots on the first connection and keeps it on hold
until the guest is ready (usually around 12s). If there are no connections for
10 minutes, the guest is stopped. The data disk is kept across these reboots,
even with nix-darwin's `nix.linux-builder.ephemeral`.
The `ephemeral` setting wipes the disk only during the launchd service start.
Set `virtualisation.vz.idleTimeout` to a number of seconds, or to `null` to keep
the guest running forever.

The guest console goes to the macOS unified log by default; read it with:

```ShellSession
$ /usr/bin/log show --last 5m --predicate 'subsystem == "systems.applicative.vzvm"'
```

The `virtualisation.vz.*` NixOS options configure the backend further, e.g.
`virtualisation.vz.nestedVirtualization` gives the guest a working `/dev/kvm` for
running NixOS integration tests on the builder (macOS 15+, M3 or newer).

## Related cairns

- [[nix-reference]]

+++
name = "nix-setting-sandbox"
description = "nix.conf setting sandbox -- If set to `true`, builds are performed in a *sandboxed environment*, i.e., they're isolated from the normal file system hierarchy and only see their dependencies in the Nix store, the temporary bui..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-sandbox", "build-use-chroot", "build-use-sandbox"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: sandbox

`sandbox = ...` in nix.conf, `--sandbox` / `--option sandbox ...` on the command line.

aliases: `build-use-chroot`, `build-use-sandbox`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | yes | `true` |  |
| lix 2.96.0 | yes | `true` |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set to `true`, builds are performed in a *sandboxed
environment*, i.e., they're isolated from the normal file system
hierarchy and only see their dependencies in the Nix store,
the temporary build directory, private versions of `/proc`,
`/dev`, `/dev/shm` and `/dev/pts` (on Linux), and the paths
configured with the `sandbox-paths` option. This is useful to
prevent undeclared dependencies on files in directories such as
`/usr/bin`. In addition, on Linux, builds run in private PID,
mount, network, IPC and UTS namespaces to isolate them from other
processes in the system (except that fixed-output derivations do
not run in private network namespace to ensure they can access the
network).

Currently, sandboxing only work on Linux and macOS. The use of a
sandbox requires that Nix is run as root (so you should use the
"build users" feature to perform the actual builds under different
users than root).

If this option is set to `relaxed`, then fixed-output derivations
and derivations that have the `__noChroot` attribute set to `true`
do not run in sandboxes.

The default is `true` on Linux and `false` on all other platforms.

## doc (lix 2.95.4, lix 2.96.0)

If set to `true`, builds will be performed in a *sandboxed
environment*, i.e., they’re isolated from the normal file system
hierarchy and will only see their dependencies in the Nix store,
the temporary build directory, private versions of `/proc`,
`/dev`, `/dev/shm` and `/dev/pts` (on Linux), and the paths
configured with the `sandbox-paths` option. This is useful to
prevent undeclared dependencies on files in directories such as
`/usr/bin`. In addition, on Linux, builds run in private PID,
mount, network, IPC and UTS namespaces to isolate them from other
processes in the system (except that fixed-output derivations do
not run in private network namespace to ensure they can access the
network).

Currently, sandboxing only work on Linux and macOS. The use of a
sandbox requires that Lix is run as root (so you should use the
“build users” feature to perform the actual builds under different
users than root).

If this option is set to `relaxed`, then fixed-output derivations
and derivations that have the `__noChroot` attribute set to `true`
do not run in sandboxes.

The default is `true` on Linux and `false` on all other platforms.

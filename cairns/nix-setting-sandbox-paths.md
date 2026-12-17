+++
name = "nix-setting-sandbox-paths"
description = "nix.conf setting sandbox-paths -- A list of paths bind-mounted into Nix sandbox environments."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-sandbox-paths", "build-chroot-dirs", "build-sandbox-paths"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: sandbox-paths

`sandbox-paths = ...` in nix.conf, `--sandbox-paths` / `--option sandbox-paths ...` on the command line.

aliases: `build-chroot-dirs`, `build-sandbox-paths`

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `{}` |  |
| nix 2.36.0 | yes | `{}` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `{}` |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | yes | `{}` |  |
| nixdram 2.36.0-4 | yes | `{}` |  |
| nixsuper 2.35.0pre-b327961 | yes | `{}` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of paths bind-mounted into Nix sandbox environments. You can
use the syntax `target=source` to mount a path in a different
location in the sandbox; for instance, `/bin=/nix-bin` mounts
the path `/nix-bin` as `/bin` inside the sandbox. If *source* is
followed by `?`, then it is not an error if *source* does not exist;
for example, `/dev/nvidiactl?` specifies that `/dev/nvidiactl`
only be mounted in the sandbox if it exists in the host filesystem.

If the source is in the Nix store, then its closure is added to
the sandbox as well.

Depending on how Nix was built, the default value for this option
may be empty or provide `/bin/sh` as a bind-mount of `bash`.

## doc (lix 2.95.4, lix 2.96.0)

A list of paths bind-mounted into Nix sandbox environments. You can
use the syntax `target=source` to mount a path in a different
location in the sandbox; for instance, `/bin=/nix-bin` will mount
the path `/nix-bin` as `/bin` inside the sandbox. If *source* is
followed by `?`, then it is not an error if *source* does not exist;
for example, `/dev/nvidiactl?` specifies that `/dev/nvidiactl` will
only be mounted in the sandbox if it exists in the host filesystem.

If the source is in the Nix store, then its closure will be added to
the sandbox as well.

Depending on how Lix was built, the default value for this option
may be empty or provide `/bin/sh` as a bind-mount of `bash`.

+++
name = "nix-setting-accept-flake-config"
description = "nix.conf setting accept-flake-config -- Whether to accept Nix configuration settings from a flake without prompting."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-accept-flake-config"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: accept-flake-config

`accept-flake-config = ...` in nix.conf, `--accept-flake-config` / `--option accept-flake-config ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `false` | `flakes` |
| nix 2.36.0 | yes | `false` | `flakes` |
| determinate 3.24.5-main.59ec5e4 | yes | `false` |  |
| lix 2.95.4 | yes | `"ask"` | `flakes` |
| lix 2.96.0 | yes | `"ask"` | `flakes` |
| manix 2.37.0pre-5cc4538 | yes | `false` | `flakes` |
| nixdram 2.36.0-4 | yes | `false` | `flakes` |
| nixsuper 2.35.0pre-b327961 | yes | `false` | `flakes` |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

Whether to accept Nix configuration settings from a flake without prompting.

## doc (lix 2.95.4, lix 2.96.0)

Whether to accept Lix configuration from the `nixConfig` attribute of
a flake. Doing so as a trusted user allows Nix flakes to gain root
access on your machine if they set one of the several
trusted-user-only settings that execute commands as root.

If set to `true`, such configuration will be accepted without asking;
this is almost always a very bad idea. Setting this to `ask` will
prompt the user each time whether to allow a certain configuration
option set this way, and offer to optionally remember their choice.
When set to `false`, the configuration will be automatically
declined.

See [multi-user installations](https://docs.lix.systems/manual/lix/stable/installation/multi-user.html)
for more details on the Lix security model.

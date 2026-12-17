+++
name = "nix-setting-sandbox-build-dir"
description = "nix.conf setting sandbox-build-dir -- *Linux only* The build directory inside the sandbox."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-sandbox-build-dir"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: sandbox-build-dir

`sandbox-build-dir = ...` in nix.conf, `--sandbox-build-dir` / `--option sandbox-build-dir ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `"/build"` |  |
| nix 2.36.0 | yes | `"/build"` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `"/build"` |  |
| lix 2.95.4 | yes | `"/build"` |  |
| lix 2.96.0 | yes | `"/build"` |  |
| manix 2.37.0pre-5cc4538 | yes | `"/build"` |  |
| nixdram 2.36.0-4 | yes | `"/build"` |  |
| nixsuper 2.35.0pre-b327961 | yes | `"/build"` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

*Linux only*

The build directory inside the sandbox.

This directory is backed by [`build-dir`](#conf-build-dir) on the host.

## doc (lix 2.95.4, lix 2.96.0)

The build directory inside the sandbox.

This directory is backed by [`build-dir`](#conf-build-dir) on the host.

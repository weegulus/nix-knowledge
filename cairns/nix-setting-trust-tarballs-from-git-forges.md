+++
name = "nix-setting-trust-tarballs-from-git-forges"
description = "nix.conf setting trust-tarballs-from-git-forges -- If enabled (the default), Nix considers tarballs from GitHub and similar Git forges to be locked if a Git revision is specified, e.g."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-trust-tarballs-from-git-forges"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: trust-tarballs-from-git-forges

`trust-tarballs-from-git-forges = ...` in nix.conf, `--trust-tarballs-from-git-forges` / `--option trust-tarballs-from-git-forges ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `true` |  |
| nix 2.36.0 | yes | `true` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `true` |  |
| lix 2.95.4 | no |  |  |
| lix 2.96.0 | no |  |  |
| manix 2.37.0pre-5cc4538 | yes | `true` |  |
| nixdram 2.36.0-4 | yes | `true` |  |
| nixsuper 2.35.0pre-b327961 | yes | `true` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If enabled (the default), Nix considers tarballs from
GitHub and similar Git forges to be locked if a Git revision
is specified,
e.g. `github:NixOS/patchelf/7c2f768bf9601268a4e71c2ebe91e2011918a70f`.
This requires Nix to trust that the provider returns the
correct contents for the specified Git revision.

If disabled, such tarballs are only considered locked if a
`narHash` attribute is specified,
e.g. `github:NixOS/patchelf/7c2f768bf9601268a4e71c2ebe91e2011918a70f?narHash=sha256-PPXqKY2hJng4DBVE0I4xshv/vGLUskL7jl53roB8UdU%3D`.

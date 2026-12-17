+++
name = "nix-setting-ignored-acls"
description = "nix.conf setting ignored-acls -- A list of ACLs that should be ignored, normally Nix attempts to remove all ACLs from files and directories in the Nix store, but some ACLs like `security.selinux` or `system.nfs4_acl` can't be remo..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-ignored-acls"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: ignored-acls

`ignored-acls = ...` in nix.conf, `--ignored-acls` / `--option ignored-acls ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| nix 2.36.0 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| lix 2.95.4 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| lix 2.96.0 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| manix 2.37.0pre-5cc4538 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| nixdram 2.36.0-4 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |
| nixsuper 2.35.0pre-b327961 | yes | `["security.csm", "security.selinux", "system.nfs4_acl"]` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, determinate 3.24.5-main.59ec5e4, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

A list of ACLs that should be ignored, normally Nix attempts to
remove all ACLs from files and directories in the Nix store, but
some ACLs like `security.selinux` or `system.nfs4_acl` can't be
removed even by root. Therefore it's best to just ignore them.

## doc (lix 2.95.4, lix 2.96.0)

A list of ACLs that should be ignored, normally Lix attempts to
remove all ACLs from files and directories in the Nix store, but
some ACLs like `security.selinux` or `system.nfs4_acl` can't be
removed even by root. Therefore it's best to just ignore them.

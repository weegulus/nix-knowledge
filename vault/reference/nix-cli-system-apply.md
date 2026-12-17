---
source: cairns/nix-cli-system-apply.md
tags: [nix-ref-generated, nix-ref-cli, nix-system-apply]
type: reference
status: active
verified: 2026-12-08
---

> nix system apply -- activate a NixOS system configuration and make it the default boot configuration

# nix system apply

`nix system apply [installable]`

activate a NixOS system configuration and make it the default boot configuration

## availability

| implementation | status |
|---|---|
| nix 2.35.6+jobserver (live) | no |
| nix 2.36.0 | no |
| determinate 3.24.5-main.59ec5e4 | no |
| lix 2.95.4 | no |
| lix 2.96.0 | no |
| manix 2.37.0pre-5cc4538 | yes, needs `nix-command` |
| nixdram 2.36.0-4 | no |
| nixsuper 2.35.0pre-b327961 | yes, needs `nix-command` |

## flags

- `--profile` *path*: The profile to operate on.

## shared flag groups

- Common evaluation options (`nix-cli-flags-common-evaluation-options`): `--arg`, `--arg-from-file`, `--arg-from-stdin`, `--argstr`, `--debugger`, `--eval-store`, `--impure`, `--include`, `--override-flake`
- Common flake-related options (`nix-cli-flags-common-flake-related-options`): `--commit-lock-file`, `--inputs-from`, `--no-registries`, `--no-update-lock-file`, `--no-write-lock-file`, `--output-lock-file`, `--override-input`, `--recreate-lock-file`, `--reference-lock-file`, `--update-input`
- Miscellaneous global options (`nix-cli-flags-miscellaneous-global-options`): `--repair`
- Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables) (`nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2`): `--apply-to-installable`, `--call-package`, `--expr`, `--file`, `--override`, `--override-attrs`, `--override-from`, `--override-pkg`, `--with`

## doc (manix 2.37.0pre-5cc4538, nixsuper 2.35.0pre-b327961)

# Description

This command activates NixOS configurations and sets it as the default boot configuration.

The `profile` parameter is used to specify the system profile to use.

The default system profile is `/nix/var/nix/profiles/system`.

A system profile named `hello` would be located at `/nix/var/nix/profiles/system-profiles/hello`.

## Related cairns

- [[nix-reference]]
- [[nix-cli-flags-common-evaluation-options]]
- [[nix-cli-flags-common-flake-related-options]]
- [[nix-cli-flags-miscellaneous-global-options]]
- [[nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2]]
- [[nix-cli-system]]

+++
name = "nix-setting-pre-build-hook"
description = "nix.conf setting pre-build-hook -- If set, the path to a program that can set extra derivation-specific settings for this system."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-pre-build-hook"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: pre-build-hook

`pre-build-hook = ...` in nix.conf, `--pre-build-hook` / `--option pre-build-hook ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | yes | `""` |  |
| nix 2.36.0 | yes | `""` |  |
| determinate 3.24.5-main.59ec5e4 | yes | `""` |  |
| lix 2.95.4 | yes | `""` |  |
| lix 2.96.0 | yes | `""` |  |
| manix 2.37.0pre-5cc4538 | yes | `""` |  |
| nixdram 2.36.0-4 | yes | `""` |  |
| nixsuper 2.35.0pre-b327961 | yes | `""` |  |

## doc (nix 2.35.6+jobserver (live), nix 2.36.0, manix 2.37.0pre-5cc4538, nixdram 2.36.0-4, nixsuper 2.35.0pre-b327961)

If set, the path to a program that can set extra derivation-specific
settings for this system. This is used for settings that can't be
captured by the derivation model itself and are too variable between
different versions of the same system to be hard-coded into nix.

The hook is passed the derivation path and, if sandboxes are
enabled, the sandbox directory. It can then modify the sandbox and
send a series of commands to modify various settings to stdout. The
currently recognized commands are:

  - `extra-sandbox-paths`\
    Pass a list of files and directories to be included in the
    sandbox for this build. One entry per line, terminated by an
    empty line. Entries have the same format as `sandbox-paths`.

## doc (determinate 3.24.5-main.59ec5e4)

If set, the path to a program that can set extra derivation-specific
settings for this system. This is used for settings that can't be
captured by the derivation model itself and are too variable between
different versions of the same system to be hard-coded into nix.

The hook receives the derivation to be built as JSON in the file
pointed to by the environment variable `NIX_DERIVATION_V4`. See
[@docroot@/protocols/json/derivation/index.md](@docroot@/protocols/json/derivation/index.md)
for the format. For example, to read the `requiredSystemFeatures`
attribute:

```sh
jq -r '.env.requiredSystemFeatures' < "$NIX_DERIVATION_V4"
```

> **Deprecated**
> Using the derivation store path passed as `argv[1]` to inspect the
> derivation is deprecated and not recommended. This path may not
> exist when Nix is invoked as a remote builder.

If sandboxes are enabled, the hook also receives the sandbox
directory as `argv[2]`. It can send a series of commands to modify
various settings to stdout. The currently recognized commands are:

  - `extra-sandbox-paths`\
    Pass a list of files and directories to be included in the
    sandbox for this build. One entry per line, terminated by an
    empty line. Entries have the same format as `sandbox-paths`.

## doc (lix 2.95.4, lix 2.96.0)

If set, the path to a program that can set extra derivation-specific
settings for this system. This is used for settings that can't be
captured by the derivation model itself and are too variable between
different versions of the same system to be hard-coded into nix.

At the time of running the hook, the derivation may or may not exist on disk (and, e.g. won't exist in the case of many remote builds).

The hook is passed the derivation path and, if sandboxes are
enabled, the sandbox directory. It can then modify the sandbox and
send a series of commands to modify various settings to stdout. The
currently recognized commands are:

  - `extra-sandbox-paths`\
    Pass a list of files and directories to be included in the
    sandbox for this build. One entry per line, terminated by an
    empty line. Entries have the same format as `sandbox-paths`.

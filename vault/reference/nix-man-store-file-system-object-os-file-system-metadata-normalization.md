---
source: cairns/nix-man-store-file-system-object-os-file-system-metadata-normalization.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-store-file-system-object-os-file-system-metadata-normalization

> nix 2.35.6+jobserver (live) manual, store/file-system-object/os-file-system.md: Metadata normalization -- File systems typically contain other metadata that is outside Nix's data model.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/store/file-system-object/os-file-system.md`
url: https://nix.dev/manual/nix/latest/store/file-system-object/os-file-system.html

## Metadata normalization

File systems typically contain other metadata that is outside Nix's data model.
To avoid this other metadata being a side channel and source of nondeterminism, Nix is careful to normalize to fixed values.
For example, on Unix, the following metadata normalization occurs:

- The creation and last modification timestamps on all files are set to Unix Epoch 1s (00:00:01 1/1/1970 UTC)

- The group is set to the [default group](https://nix.dev/manual/nix/latest/command-ref/conf-file.html#conf-build-users-group)

- The Unix mode of the file to 0444 or 0555 (i.e., read-only, with execute permission enabled if the file was originally executable).

- Any possible `setuid` and `setgid` bits are cleared.

  > **Note**
  >
  > `setuid` and `setgid` programs are not currently supported by Nix.
  > These special file system permissions are in general a security footgun, and with data owned by different users in different stores, it would especially be a hazard when copying store objects between stores.
  >
  > This restriction has not proved to be onerous in practice.
  > For example, NixOS uses so called setuid-wrappers which are outside the store.

> **Explanation**
>
> As discussed before, Nix essentially shares its file system object data model with other tools like Git.
> But those tools tend to ignore this metadata in both directions --- when reading files, like Nix, but when writing files, timestamps are set organically, and the user is free to set other special permissions (`setuid`, `setgid`, sticky, etc.) however they like.
> Normalizing, and not just ignoring, this metadata is therefore what distinguishes Nix from these other tools more than the file system object data model itself.
>
> Nix's approach is motivated by deterministic building. Whereas Git can assume that humans running commands will simply ignore timestamps etc. as appropriate, understanding they are local and ephemeral, Nix aims to run software that was not necessarily designed with Nix in mind, and is unaware of whatever sandboxing/virtualization is in place.

## Related cairns

- [[nix-reference]]

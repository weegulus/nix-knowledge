---
source: cairns/nix-run-is-not-tied-to-nixpkgs.md
tags: [nix-run, comma, unfree, nixpkgs, nix-index-database]
type: reference
status: migrated
verified: 2026-10-30
---

# nix-run-is-not-tied-to-nixpkgs

> `nix run` is not tied to your nixpkgs: a flake ref pins whatever nixpkgs revision it names. What it does require is that you already know the ref and the attribute name. Measured: a command is not always an attribute (ffprobe ships inside ffmpeg), a version needs the revision that shipped it, and unfree packages need NIXPKGS_ALLOW_UNFREE=1 with --impure.

Measured 2026-10-30: `nix eval` of one package across three channel refs, `ffprobe` against `ffmpeg` as flake attrs, `discord.drvPath` through a flake ref with and without `NIXPKGS_ALLOW_UNFREE=1 --impure`, and the db-less bundled `nix-locate` forced first on PATH; plus a read of nix-index-database's `nixos-module.nix`.

## What is true, and what is not

- **FALSE:** "`nix run` ties you to your version of nixpkgs." `nix run github:NixOS/nixpkgs/nixos-25.11#<pkg>`, `...nixos-26.05#<pkg>` and `...nixos-unstable#<pkg>` gave three different versions of one package (0.10.2, 0.11.2 and 0.11.7). A flake ref pins whatever nixpkgs it names.
- **TRUE:** you have to already know the **ref** and the **attribute name**. Something has to work out both.

| you have | `nix run` needs |
| --- | --- |
| a command (`ffprobe`) | an attribute, and `ffprobe` is not one: it ships inside `ffmpeg`, so a lookup (for example the nix-index database) is needed to find which package ships it |
| a version (`jq` 1.5) | the channel, tag or commit that shipped it |
| an unfree package | `NIXPKGS_ALLOW_UNFREE=1` and `--impure`, otherwise it is refused |

The command and unfree rows were run on 2026-10-30. `nix eval github:NixOS/nixpkgs/nixos-unstable#ffprobe.name` errors with "does not provide attribute", `#ffmpeg.name` gives `ffmpeg-9.0.2`. `#discord.drvPath` fails on the meta assert through a plain flake ref and succeeds with the env var and `--impure`. NOTE `#discord.name` SUCCEEDS without the env var, so a `.name` eval proves nothing about unfree; test at the derivation level.

## Command to package is not new

command to package is nix-index's idea and comma's loop. A tool built on `nix run` has to add something beyond that, such as version to revision, or keeping the name lookup and the build on **the same nixpkgs tree** (see [[comma-use-channel-trap]] for what happens when they differ).

## nix-index-database and the db-carrying nix-locate

- nix-index-database's NixOS module sets `programs.nix-index.package = nix-index-with-db` (that is where the db-carrying binary comes from) and only installs comma when `programs.nix-index-database.comma.enable` is set.
- nixpkgs' own `programs.nix-index` module installs the tool and the shell hooks and no database.
- **The db-carrying `nix-locate` on PATH ignores `HOME` and `NIX_INDEX_DATABASE`.** `NIX_INDEX_DATABASE=/nonexistent nix-locate ...` still answers. To test the no-db case, put the plain nix-index `bin/` FIRST on PATH; do not just move `HOME`.

## Not verified

That `nix run` has no version-to-revision lookup is an inference from how it takes a ref, not something proved. If a way to do it turns up, test it directly.

## Related cairns

- [[comma-use-channel-trap]]
- [[nix-index-db-provenance]]
- [[nixpkgs-multiverse]]

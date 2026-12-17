+++
name = "nix-lib-cli-tocommandlineshellgnu"
description = "lib.cli.toCommandLineShellGNU -- Converts the given attributes into a single shell-escaped command-line string."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-cli-tocommandlineshellgnu"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.cli.toCommandLineShellGNU

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/cli.nix:180` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/cli/toCommandLineShellGNU/

Converts the given attributes into a single shell-escaped command-line
string.
Similar to `toCommandLineGNU`, but returns a single escaped string instead
of a list of arguments.
For further reference see:
[`lib.cli.toCommandLineGNU`](#function-library-lib.cli.toCommandLineGNU)

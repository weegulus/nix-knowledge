+++
name = "nixpkgs-man-hooks-installagentskills-installskill"
description = "nixpkgs manual, hooks/installAgentSkills.section.md: `installSkill` -- The `installSkill` function takes one or two arguments: a directory to copy to the install location, and an optional base directory."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installAgentSkills.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installAgentSkills-installSkill

## `installSkill` {#installAgentSkills-installSkill}

The `installSkill` function takes one or two arguments: a directory to copy to the install location, and an optional base directory.

NB: passing a SKILL.md file directly as the first argument will fail as skills often contain other examples and tooling within the same directory.

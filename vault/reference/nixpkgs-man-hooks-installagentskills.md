---
source: cairns/nixpkgs-man-hooks-installagentskills.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installagentskills

> nixpkgs manual, hooks/installAgentSkills.section.md: `installAgentSkills` -- This hook automatically installs LLM agent skills into the proper location in `$out/share/skills/($pname|$base)/$skill/`.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installAgentSkills.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installAgentSkills

# `installAgentSkills` {#installAgentSkills}

This hook automatically installs LLM agent skills into the proper location in `$out/share/skills/($pname|$base)/$skill/`.

Agents do not scan package outputs themselves. Expose skills via `environment.pathsToLink = [ "/share/skills" ];` and symlink the wanted `share/skills/<pname>/<skill>` directories into the agent's skill directory (e.g. `~/.claude/skills/`).

The automatic behavior of the hook can be disabled by setting the `dontInstallAgentSkills` variable to true.

Additionally, it exposes the `installSkill` function that can be used from `postInstall`

## Related cairns

- [[nix-reference]]

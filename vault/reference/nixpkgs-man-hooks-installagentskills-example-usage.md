---
source: cairns/nixpkgs-man-hooks-installagentskills-example-usage.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-hooks-installagentskills-example-usage

> nixpkgs manual, hooks/installAgentSkills.section.md: Example Usage --

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/hooks/installAgentSkills.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#installAgentSkills-installSkill-exampleusage

### Example Usage {#installAgentSkills-installSkill-exampleusage}

```nix
{
  nativeBuildInputs = [ installAgentSkills ];

  postInstall = ''
    installSkill skills/skill-xyz
  '';
  # installs to $out/share/skills/$pname/skill-xyz

  # OR

  postInstall = ''
    installSkill skills/skill-xyz random-base
  '';
  # installs to $out/share/skills/random-base/skill-xyz
}
```

Where `skills/skill-xyz` may look like:

```
skills/skill-xyz:
  - SKILL.md
  - scripts/
  - references/
  - assets/
  - ...
```

## Related cairns

- [[nix-reference]]

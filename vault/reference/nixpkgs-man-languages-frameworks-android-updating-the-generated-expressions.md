---
source: cairns/nixpkgs-man-languages-frameworks-android-updating-the-generated-expressions.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-android-updating-the-generated-expressions

> nixpkgs manual, languages-frameworks/android.section.md: Updating the generated expressions -- repo.json is generated from XML files that the Android Studio package manager uses.

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/android.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#updating-the-generated-expressions

## Updating the generated expressions {#updating-the-generated-expressions}

repo.json is generated from XML files that the Android Studio package manager uses.
To update the expressions run the `update.sh` script that is stored in the
`pkgs/development/mobile/androidenv/` subdirectory:

```bash
./update.sh
```

This is run automatically by the nixpkgs update script.

## Related cairns

- [[nix-reference]]

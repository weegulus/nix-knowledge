---
source: cairns/nix-man-command-ref-nix-collect-garbage-locations-searched-for-profiles.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nix-man-command-ref-nix-collect-garbage-locations-searched-for-profiles

> nix 2.35.6+jobserver (live) manual, command-ref/nix-collect-garbage.md: Locations searched for profiles -- `nix-collect-garbage` cannot know about all profiles; that information doesn't exist.

source: `/nix/store/zqzyaq01d4paz8gp3xnlzldwmagc33qq-source/doc/manual/source/command-ref/nix-collect-garbage.md`
url: https://nix.dev/manual/nix/latest/command-ref/nix-collect-garbage.html

## Locations searched for profiles

`nix-collect-garbage` cannot know about all profiles; that information doesn't exist.
Instead, it looks in a few locations, and acts on all profiles it finds there:

1. The default profile locations as specified in the [profiles] section of the manual.

2. > **NOTE**
   >
   > Not stable; subject to change
   >
   > Do not rely on this functionality; it just exists for migration purposes and may change in the future.
   > These deprecated paths remain a private implementation detail of Nix.

   `$NIX_STATE_DIR/profiles` and `$NIX_STATE_DIR/profiles/per-user`.

   With the exception of `$NIX_STATE_DIR/profiles/per-user/root` and `$NIX_STATE_DIR/profiles/default`, these directories are no longer used by other commands.
   `nix-collect-garbage` looks there anyways in order to clean up profiles from older versions of Nix.

## Related cairns

- [[nix-reference]]

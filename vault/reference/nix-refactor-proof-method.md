---
source: cairns/nix-refactor-proof-method.md
tags: [nix, refactor, drvPath, proof, structuredAttrs, drvwalk, scratch-tree, patch]
type: reference
status: migrated
verified: 2026-12-09
---

# nix-refactor-proof-method

> How a large nix config refactor can be proven safe phase by phase without touching the live tree until a patch is applied: scratch copy, scripted edits, formatter, and the host toplevel drvPath compared per phase. Reorder-only changes are classified by a token-multiset compare that MUST include structuredAttrs or it passes vacuously; file moves are proven with byte-identical cmp; hosts that do not exist yet are probed with extendModules.

Measurement basis (2026-12-09): the scripts were exercised on every phase of a multi-phase config refactor. The final apply-and-verify block was run end to end in a scratch copy (apply, drvPath read back).

## The loop (one phase)

1. Copy the config tree (minus VCS metadata and `result`) to a scratch dir and `git init` plus commit a baseline there.
2. A script does the edits, with idempotent asserts (every `old` string appears exactly once). Files containing non-ASCII characters are edited as BYTES, with the non-ASCII sequences compared before and after. A formatter then runs over every touched `.nix`.
3. Evaluate `nixosConfigurations.<host>.config.system.build.toplevel.drvPath` in the scratch tree and compare to the previous phase. Identical = done. Different = explain every difference (below), never "close enough".
4. `git diff --binary` becomes `<phase>.patch`. The edit script is kept beside it.
5. The apply-and-verify block is tested before it is handed over, and it guards on the drv: it `git apply`s the patch, evaluates the toplevel drvPath, compares the first 32 characters of the hash to the expected one, prints the drv, and only if they match goes on to the next step.

Lessons from the apply block: run `git apply --check` first, expand `~` yourself because it is not expanded inside a string handed to an external command, and skip any rebuild step when the toplevel did not move.

## Explaining a drv that moved: reorder-only vs real change

A script walks both closures and prints the leaf derivations that differ. A second script then classifies each leaf: tokenise the env of both, sort, diff. The same multiset of tokens means REORDER (a merge order moved, nothing semantic); otherwise it is CHANGED with the token diff. Reorder-only is the expected result of moving modules between files (list merges follow import order).

**The blind spot:** a derivation built with `__structuredAttrs = true` has an `env` holding only `out`; the real inputs live in `.structuredAttrs`. A compare over `env` alone sees two empty multisets and says REORDER for a real change. The compare must union `(.env | del(.out))` with `(.structuredAttrs | del(.outputs))`. Any token compare needs a control that can flip: feed it two derivations you KNOW differ and check that it says CHANGED.

Also: walking the closures while the new drv has not been written yet reports spurious "only-old" entries (a race); rerun.

## The other proofs

- **File moves and copies:** `cmp` byte-identical, not "looks the same".
- **A host or feature that does not exist yet:** `extendModules` on an existing host with the relevant preset options toggled, or a throwaway host directory in the scratch copy, then count packages and compare enables.
- **Eval cost per phase:** `/usr/bin/time -v`, n=3, interleaved against the previous phase, `GC_INITIAL_HEAP_SIZE=4G`, eval-cache off (see [[nix-eval-profiler]]).

## What a drv-identical result does NOT prove

It proves the evaluated config is the same, not that anything RUNS. Regressions that stay drv-identical and still break: shell helper scripts that write to a directory removed by a move, and a `User = user;` string interpolation missed because the search was for the `${user}` form. Cover that half with a VM test, and run a test activation before a switch.

## Related cairns

- [[only-imports-vs-config]]
- [[nix-eval-profiler]]

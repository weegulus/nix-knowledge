---
source: cairns/nix-flake-show-works.md
tags: [nix, flake, flakeless, eval]
type: reference
status: migrated
verified: 2026-08-15
---

# nix-flake-show-works

> nix flake show walks into nixosConfigurations far enough to trip assertions, so it is not a cheap metadata-only walk; flake eval only sees tracked files, and --impure does not help; and the flakeless `nix eval -f <file> --apply` applies to the raw lambda, so a function-valued file needs `f {}`.

Measured 2026-08-06 to 2026-08-15 against a flake exposing `nixosConfigurations` and `packages`.

## flake show is not a cheap metadata walk

`nix flake show` does not only evaluate output *metadata*. Measured 2026-08-14, it **failed outright** on an assertion inside `nixosConfigurations`, with `while evaluating the option 'system.build.toplevel'` in the trace. `show` walks into the NixOS config far enough to trip assertions. Do not rely on it being a cheap metadata-only walk.

`--impure` was NOT needed for `show` on that flake: a pure run gave a byte-identical tree to the impure run.

`checks.<system>.<host>` still renders *"omitted due to use of import from derivation"*, which is cosmetic to `show` only.

## An assertion that only fires under flake eval

A module that defaults an option from a **gitignored** file reads empty under flake eval, because the file is not part of the source, and an assertion on that option fires. `--impure` does not help, because the file was never copied into the store. The fix is to track the file. Full mechanism in [[flake-eval-tracked-files-only]].

After the fix, `nix flake show` exits 0 and renders the full tree, and `nix eval '.#nixosConfigurations.<host>.config.system.build.toplevel.drvPath'` succeeds **purely**.

## Flakeless equivalent (no flake CLI)

To enumerate outputs without the flake CLI, evaluate the entry file directly. GOTCHA: if that file is a FUNCTION (`{ ... }@overrides: ...`), `nix eval --apply` applies your function to the RAW file value, which is the lambda, not its result. So `--apply builtins.attrNames` chokes with `expected a set but found a function: «lambda»`. The function has to be called first with `f {}` (`{}` = empty overrides, everything defaults), as in `nix eval -f <file>.nix --apply 'f: builtins.attrNames (f {})'`, and similarly `(f {}).packages.<system>` for the packages.

Note the asymmetry with `nix-build` and `nh`: those auto-call a defaulted function, but `nix eval --apply` does NOT, because `--apply` binds to the lambda, so the caller must do `f {}`. Both verified live 2026-08-06.

## Bottom line

Two roads, both confirmed working: `nix flake show` for the tree (with the caveat that it evaluates deep enough to fail on config assertions), or file-based `nix eval -f <file>.nix --apply 'f: ... (f {}) ...'` to stay off the flake CLI entirely.

## Related cairns

- [[flake-eval-tracked-files-only]]

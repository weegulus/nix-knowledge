---
source: cairns/nix-pipe-operators.md
tags: [nix, lix, pipe, pipe-operators, pipe-operator, lib-pipe, experimental-features, language]
type: reference
status: migrated
verified: 2026-12-07
---

# nix-pipe-operators

> Nix's |> and <| pipe operators are experimental in every implementation and the flag is spelled differently: CppNix `pipe-operators`, Lix `pipe-operator`. Each warns and leaves pipes off on the other's name, so list both. Mixing |> and <| unparenthesised is a syntax error in CppNix and parses in Lix. lib.pipe is the flag-free equivalent. Tested 2026-12-07.

Measurement basis (2026-12-07): every expression below was evaluated on nix 2.35.6+1 and lix 2.95.4 (`nixpkgs#lix`). PR NixOS/nix#11131's merge date and its ancestry against the 2.23.0 and 2.24.0 tags were checked with `gh api compare`, RFC 148's state with `gh api`, Lix 2.91 from `rl-2.91.md` in the lix 2.95.4 source, and `lib.pipe` from nixdoc on the tested nixpkgs revision. NOT tested: nix 2.36.0 or Determinate behaviour (2.36.0 lists the feature in its dump; behaviour is assumed identical to 2.35.6).

## What they are

`x |> f` is `f x`, and `f <| x` is `f x`. A chain reads in the order it runs, instead of inside out.

Nesting calls by hand is easy to get wrong. A four-stage chain (map, sort, unique, join) written inside out as `lib.unique lib.sort (p: q: p < q) (...)` passes `lib.sort` itself to `lib.unique` and fails with `expected a list but found the built-in function 'sort'`. The pipe and `lib.pipe` forms of the same chain evaluate correctly.

## The flag is spelled differently per implementation (TESTED)

| implementation | feature name | the other name |
|---|---|---|
| nix 2.35.6 (CppNix) | `pipe-operators` | `pipe-operator` -> `warning: unknown experimental feature 'pipe-operator'`, then `experimental Nix feature 'pipe-operators' is disabled` |
| lix 2.95.4 | `pipe-operator` | `pipe-operators` -> `warning: unknown experimental feature 'pipe-operators'`, then `Pipe operator is disabled` |

So a config moved between them silently loses pipes (a warning, then an eval error at first use). **Listing both works on both** (each warns once about the name it does not know):

```nix
nix.settings.experimental-features = [ "nix-command" "flakes" "pipe-operators" "pipe-operator" ];
```

Code written with the CppNix spelling does nothing on Lix.

## Precedence and mixing (TESTED)

| expression | nix 2.35.6 | lix 2.95.4 |
|---|---|---|
| `1 \|> (x: x + 1) \|> (x: x * 10)` | 20 | 20 |
| `(x: x * 10) <\| (x: x + 1) <\| 1` | 20 | 20 |
| `1 + 1 \|> (x: x * 10)` | 20 (arithmetic binds tighter) | 20 |
| `[1 2] \|> builtins.length <\| 0` | **syntax error** `unexpected '<\|'` | parses as `([1 2] \|> length) <\| 0`, eval error calling 2 |
| `builtins.length <\| [1 2] \|> (x: x)` | **syntax error** `unexpected '\|>'` | 2 (`\|>` binds tighter) |

Mixing the two directions without parens is a hard parse error in CppNix and legal in Lix, where `<|` binds looser than `|>`. Lix's grammar gives `<|` precedence 16 against 15 for `|>`; the table above is the observed behaviour. Do not mix them.

## Status and history

- CppNix: landed in **2.24.0** via PR NixOS/nix#11131 "libexpr: experimental pipe operators", merged 2024-07-25 (`gh api`: the merge commit is an ancestor of the 2.24.0 tag and not of 2.23.0). Still experimental in 2.35.6 and 2.36.0 (both `__dump-xp-features`).
- Lix: added in **2.91** (`rl-2.91.md`: "Pipe operator `|>` (experimental) ... enable `--extra-experimental-features pipe-operator`").
- RFC 148 "Pipe operator" (NixOS/rfcs#148) is still **open** (`gh api`, 2026-12-07). No implementation enables it by default.

## Without the flag: `lib.pipe`

`lib.pipe value [ f g h ]` = `h (g (f value))`, defined at `lib/trivial.nix:152` on the tested nixpkgs revision. It needs no experimental feature and works on every implementation, so it is the choice for anything shared (a flake other people evaluate, nixpkgs itself, a module in a public repo). The map, sort, unique, join chain above becomes `lib.pipe <list> [ (lib.map ...) (lib.sort (p: q: p < q)) lib.unique (lib.concatMapStringsSep "," toString) ]`.

## Decision rules

- A config that stays on one implementation can use `|>`. If it may move between CppNix and Lix, enable both spellings.
- Anything someone else evaluates should use `lib.pipe`, since `|>` forces every consumer to turn on an experimental feature.
- Never mix `|>` and `<|` in one expression.

## Bootstrap and tooling notes

A config tree that already uses `|>` needs a **two-step bootstrap** on a machine that does not have the flag yet: nothing evaluates the tree until the feature is on, so the first evaluation must pass `--extra-experimental-features pipe-operators` on the command line, and the config then makes it permanent. With a config enabling only `pipe-operators` on CppNix, `nix config show experimental-features` reads `fetch-tree flakes nix-command pipe-operators`. The alejandra formatter parses `|>` and keeps one stage per line.

## Related cairns

- [[nix-reference]]
- [[nix-implementations]]
- [[nix-xp-pipe-operators]]
- [[nix-xp-pipe-operator]]
- [[nix-lib-trivial-pipe]]
- [[nix-man-language-operators-pipe-operators]]

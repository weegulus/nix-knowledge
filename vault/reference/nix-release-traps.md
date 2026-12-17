---
source: cairns/nix-release-traps.md
tags: [nix, flakes, callPackage, darwin, statix, deadnix, nixfmt, release]
type: reference
status: migrated
verified: 2026-08-10
---

# nix-release-traps

> Generic release-hygiene traps to check before publishing a flake or package: callPackage silently filling a parameter from pkgs, a dropped system (x86_64-darwin) failing at eval time rather than build time, and a lint-and-check routine worth running before anyone else does.

Measurement basis (2026-08-10): every item below was reproduced by running the tool or the eval against a real flake repository: `nixfmt --check`, `statix check`, `deadnix`, `nix flake check`, and a per-system `nix eval` of `drvPath`.

## callPackage silently fills your parameter from pkgs

A `package.nix` with a parameter `index ? ./index` is a trap. `callPackage` matches parameter names against `pkgs`, so it fills `index` with **`pkgs.index`**, a removed KDE Gear alias, and the build dies with:

```
error: The libsForQt5.index package and the corresponding top-level index alias have been removed,
as KDE Gear 5 and Plasma 5 have reached end of life.
```

Nothing in that message points at your own argument. **Any `callPackage` parameter name that collides with a nixpkgs attribute gets hijacked**, and generic names (`index`, `clone`, `source`, `config`, `time`) are exactly the risky ones. The fix is renaming the parameters to project-prefixed names.

## A dropped system bites at EVALUATION time

nixpkgs dropped `x86_64-darwin` after 26.05. The trap is that a flake can *build* for it (pin a `nixpkgs-26.05-darwin` input and `packages.x86_64-darwin.<pkg>.drvPath` evaluates fine) while **any newer nixpkgs revision throws the moment you evaluate it as that system**.

If a flake evaluates a recent nixpkgs revision at run time, the binary builds and then explodes on first use. Measured:

```
26.11 revision as x86_64-darwin  ->  throws
25.05 revision as x86_64-darwin  ->  ripgrep-14.1.1
26.05 revision as x86_64-darwin  ->  ripgrep-15.1.0
```

So "supported" needs a qualifier: it works on Intel Macs only when pinned to the 26.05 release, and versions that appeared only after the drop are unreachable there. **Building for a system is not the same as being able to evaluate nixpkgs as that system.** Check the second thing.

## The pre-release routine, in the order a critic hits it

- the formatter's check mode over every `.nix` file: formatting drift is the first thing anyone sees
- `statix check .` for nix anti-patterns
- `deadnix .` for unused bindings
- the formatter and linter of every other language the repo ships
- `nix flake check`, and READ the warnings, not just the exit code
- `nix eval .#packages.<sys>.<pkg>.drvPath` per system, for every system you CLAIM

Things that only surface once earlier ones are fixed: an import never used, an unsorted import block, subprocess calls with no explicit `check`. **Re-run the linters after fixing linters.**

`nix flake check` passing is not the same as clean. It printed `nixfmt-rfc-style is now the same as pkgs.nixfmt which should be used instead` while exiting 0, and that deprecated name was sitting in the `formatter` output.

## statix is not always right

It can suggest collapsing a `?`-based conditional chain via `or` into a fifteen-line nested parenthesised expression: same logic, strictly worse to read. Decline a suggestion like that with a reason. A linter flags a pattern, not a problem.

## Smaller ones worth remembering

- **Near-duplicate modules** should share the common part. Split the shared `options` into its own file each imports; the nixos and home-manager module systems both take `imports`.
- **`rec` in a flake output** is avoidable: bind in a `let` and `inherit` instead.
- **A file git does not track is missing from a flake's source.** If a new file never gets added, consumers get `path ... does not exist`.
- **Running linters can dirty the tree**: a linter cache directory left behind would get committed.
- **`makeWrapper --set` overrides an inherited value**, so you cannot override that env var from outside the wrapper; to test with a different value, run the wrapped script directly. Same mechanism as [[comma-use-channel-trap]].

## Related cairns

- [[comma-use-channel-trap]]

---
source: cairns/nixpkgs-man-languages-frameworks-cuelang-cuelang-schema-quick-start.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# nixpkgs-man-languages-frameworks-cuelang-cuelang-schema-quick-start

> nixpkgs manual, languages-frameworks/cuelang.section.md: Cuelang schema quick start -- Cuelang schemas are similar to JSON, here is a quick cheatsheet: - Default types includes: `null`, `string`, `bool`, `bytes`, `number`, `int`, `float`, lists...

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/languages-frameworks/cuelang.section.md`
url: https://nixos.org/manual/nixpkgs/unstable/#cuelang-quickstart

## Cuelang schema quick start {#cuelang-quickstart}

Cuelang schemas are similar to JSON, here is a quick cheatsheet:

- Default types includes: `null`, `string`, `bool`, `bytes`, `number`, `int`, `float`, lists as `[...T]` where `T` is a type.
- All structures, defined by: `myStructName: { <fields> }` are **open** -- they accept fields which are not specified.
- Closed structures can be built by doing `myStructName: close({ <fields> })` -- they are strict in what they accept.
- `#X` are **definitions**, referenced definitions are **recursively closed**, i.e. all its children structures are **closed**.
- `&` operator is the [unification operator](https://cuelang.org/docs/references/spec/#unification) (similar to a type-level merging operator), `|` is the [disjunction operator](https://cuelang.org/docs/references/spec/#disjunction) (similar to a type-level union operator).
- Values **are** types, i.e. `myStruct: { a: 3 }` is a valid type definition that only allows `3` as value.

- Read <https://cuelang.org/docs/concepts/logic/> to learn more about the semantics.
- Read <https://cuelang.org/docs/references/spec/> to learn about the language specification.

## Related cairns

- [[nix-reference]]

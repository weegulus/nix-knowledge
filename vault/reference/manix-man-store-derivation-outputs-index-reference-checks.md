---
source: cairns/manix-man-store-derivation-outputs-index-reference-checks.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-index-reference-checks

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/index.md: Reference checks -- The main checks constrain the [references][reference] of an output.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/index.md`

### Reference checks

The main checks constrain the [references][reference] of an output.
These checks vary along two axes, yielding 4 possible checks:

- Whether the check applies to the *direct* references of the output, or to its entire [closure] via *transitive* references ([requisites][requisite]).

- Whether the check *allows* a set of references (every reference must be a member of the set, though not every member needs to be referenced), or *disallows* a set of references (no reference may be a member of the set).

The four checks are:

- [*allowed references*]{#allowed-references}:
  An optional set; the output's references must be a subset of it.
  When the set is absent the check is skipped, i.e. every reference is allowed.

  For example, the empty set enforces that the output has no runtime dependencies at all.

  > **Usage note**
  >
  > This is used in NixOS to check that generated files such as initial ramdisks for booting Linux don't have accidental dependencies on other paths in the Nix store.

- [*allowed requisites*]{#allowed-requisites}:
  Like *allowed references*, but applying to the whole closure of the output:
  every transitive dependency must be a member of the set.

- [*disallowed references*]{#disallowed-references}:
  A set of which no member may be a direct reference of the output.
  (There is no need for this check to be optional: disallowing nothing is the same as skipping the check.)

- [*disallowed requisites*]{#disallowed-requisites}:
  Like *disallowed references*, but applying to the whole closure of the output:
  no member of the set may appear anywhere in the output's transitive dependencies.

The references of a store object are always store paths.
However, if every element of these sets had to be a store path, it would be hard-to-impossible to constrain references from outputs *to other outputs* of the same derivation, because in general the store paths of outputs are not known until the derivation is built.
For this reason, an element of these sets may also be an *output name* of the derivation being checked, standing for the store path of that output, whatever it turns out to be.
For example, an output can be permitted to reference itself by including its own name in its *allowed references*.

## Related cairns

- [[nix-reference]]

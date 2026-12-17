---
source: cairns/determinate-man-protocols-flake-schemas-inventory.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-flake-schemas-inventory

> determinate 3.24.5-main.59ec5e4 manual, protocols/flake-schemas.md: Inventory -- The `inventory` function returns a _node_ describing the contents of the flake output.

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/flake-schemas.md`

# Inventory

The `inventory` function returns a _node_ describing the contents of the flake output. A node is either a _leaf node_ or a _non-leaf node_. This allows nested flake output attributes to be described (e.g. `x86_64-linux.hello` inside a `packages` output).

Non-leaf nodes must have the following attribute:

| Attribute  | Description                                                                            |
| :--------- | :------------------------------------------------------------------------------------- |
| `children` | An attribute set of nodes. If this attribute is missing, the attribute is a leaf node. |

Leaf nodes can have the following attributes:

| Attribute            | Description                                                                                                                                                                                      |
| :------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `derivationAttrPath` | If not null, a list of strings denoting the attribute path of the "main" derivation of this node.                                                                                                |
| `evalChecks`         | An attribute set of Boolean values, used by `nix flake check`. Each attribute must evaluate to `true`.                                                                                           |
| `isFlakeCheck`       | Whether `nix flake check` should build the attribute denoted by `derivationAttrPath`.                                                                                                            |
| `shortDescription`   | A one-sentence description of the node (such as the `meta.description` attribute in Nixpkgs).                                                                                                    |
| `what`               | A brief human-readable string describing the type of the node, e.g. `"package"` or `"development environment"`. This is used by tools like `nix flake show` to describe the contents of a flake. |

Both leaf and non-leaf nodes can have the following attributes:

| Attribute    | Description                                                                                                                                                                                                                                                                                                                                            |
| :----------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `forSystems` | A list of Nix system types (e.g. `["x86_64-linux"]`) supported by this node. This is used by tools to skip nodes that cannot be built on the user's system. Setting this on a non-leaf node allows all the children to be skipped, regardless of the `forSystems` attributes of the children. If this attribute is not set, the node is never skipped. |
| `isLegacy`   | If set to true, this node is skipped unless the `--legacy` CLI flag is set. |

## Related cairns

- [[nix-reference]]

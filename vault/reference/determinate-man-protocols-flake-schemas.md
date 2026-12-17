---
source: cairns/determinate-man-protocols-flake-schemas.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# determinate-man-protocols-flake-schemas

> determinate 3.24.5-main.59ec5e4 manual, protocols/flake-schemas.md: Flake Schemas -- Flake schemas are a mechanism to allow tools like `nix flake show` and `nix flake check` to enumerate and check the contents of a flake in a generic way, wit...

source: `/nix/store/4c1m52651zhm25g15gs4qm1s8zfq0l4r-source/doc/manual/source/protocols/flake-schemas.md`

# Flake Schemas

Flake schemas are a mechanism to allow tools like `nix flake show` and `nix flake check` to enumerate and check the contents of a flake
in a generic way, without requiring built-in knowledge of specific flake output types like `packages` or `nixosConfigurations`.

A flake can define schemas for its outputs by defining a `schemas` output. `schemas` should be an attribute set with an attribute for
every output type that you want to be supported. If a flake does not have a `schemas` attribute, Nix uses a built-in set of schemas (namely https://github.com/DeterminateSystems/flake-schemas).

A schema is an attribute set with the following attributes:

| Attribute         | Description                                                                                                                  | Default |
| :---------------- | :----------------------------------------------------------------------------------------------------------------------------| :------ |
| `version`         | Should be set to 1                                                                                                           |         |
| `doc`             | A string containing documentation about the flake output type in Markdown format.                                            |         |
| `allowIFD`        | Whether the evaluation of the output attributes of this flake can read from derivation outputs.                              | `true`  |
| `inventory`       | A function that returns the contents of the flake output (described [below](#inventory)).                                    |         |
| `roles`           | The roles supported by this flake output type (see [below](#roles)).                                                         |         |
| `appendSystem`    | Whether the current system type is appended to the flake output attribute path, as in outputs like `packages`.               |         |
| `defaultAttrPath` | A default flake output attribute path suffix. For example, `packages` will look for `default` if no attribute path is given. |         |

## Related cairns

- [[nix-reference]]

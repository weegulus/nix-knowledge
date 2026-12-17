+++
name = "nix-cli-flags-options-that-change-the-interpretation-of-installables-docroot-command-ref-new-cli-nix-md-instal-0729f2"
description = "nix CLI flags, Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables): --all, --apply-to-installable, --call-package, --derivation, --expr, --file, --no-recursive, --override, --override-attrs, --override-from, --override-pkg, --recursive, --with"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-cli"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix CLI flag group: Options that change the interpretation of [installables](@docroot@/command-ref/new-cli/nix.md#installables)

13 flags.

- `--all` : Apply the operation to every store path.
- `--apply-to-installable` *expr*: Apply the function *expr* to each installable. [only: nixsuper 2.35.0pre-b327961]
- `--call-package` / `-C` *file*: Interpret *installables* as attribute paths relative to the callPackageable Nix expression stored in *file*. The `callPackage` function is taken from `<nixpkgs>`. Implies `--impure`. [only: nixsuper 2.35.0pre-b327961]
- `--derivation` : Operate on the store derivation rather than its outputs.
- `--expr` *expr*: Interpret *installables* as attribute paths relative to the Nix expression *expr*.
- `--file` / `-f` *file*: Interpret *installables* as attribute paths relative to the Nix expression stored in *file*. If *file* is the character -, then a Nix expression is read from standard input. Implies `--impure`.
- `--no-recursive` : Apply operation to specified paths only.
- `--override` *name* *expr*: Override derivation arguments: --override *name* *expr* [only: nixsuper 2.35.0pre-b327961]
- `--override-attrs` *expr*: Override the given derivations' attributes using *expr*. [only: nixsuper 2.35.0pre-b327961]
- `--override-from` *name* *attrpath*: Override dependency *name* of the given derivations with other packages, using *attrpath*. (Only applicable when using --file) [only: nixsuper 2.35.0pre-b327961]
- `--override-pkg` *name* *flakeref*: Override dependency *name* of the given derivations with other packages, using *flakeref*. [only: nixsuper 2.35.0pre-b327961]
- `--recursive` / `-r` : Apply operation to closure of the specified paths.
- `--with` *expr*: Enhance the given derivations using an environment specified in *expr*. [only: nixsuper 2.35.0pre-b327961]

+++
name = "nix-setting-repl-overlays"
description = "nix.conf setting repl-overlays -- A list of files containing Nix expressions that can be used to add default bindings to `nix repl` sessions."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-setting", "setting-repl-overlays"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# nix.conf: repl-overlays

`repl-overlays = ...` in nix.conf, `--repl-overlays` / `--option repl-overlays ...` on the command line.

## availability and default

| implementation | present | default | experimental feature |
|---|---|---|---|
| nix 2.35.6+jobserver (live) | no |  |  |
| nix 2.36.0 | no |  |  |
| determinate 3.24.5-main.59ec5e4 | no |  |  |
| lix 2.95.4 | yes | `[]` |  |
| lix 2.96.0 | yes | `[]` |  |
| manix 2.37.0pre-5cc4538 | no |  |  |
| nixdram 2.36.0-4 | no |  |  |
| nixsuper 2.35.0pre-b327961 | no |  |  |

## doc (lix 2.95.4)

A list of files containing Nix expressions that can be used to add
default bindings to [`nix
repl`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-repl.html) sessions.

Each file is called with three arguments:
1. An [attribute set](https://docs.lix.systems/manual/lix/stable/language/values.html#attribute-set)
   containing at least a
   [`currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem)
   attribute (this is identical to
   [`builtins.currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem),
   except that it's available in
   [`pure-eval`](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-pure-eval)
   mode).
2. The top-level bindings produced by the previous `repl-overlays`
   value (or the default top-level bindings).
3. The final top-level bindings produced by calling all
   `repl-overlays`.

For example, the following file would alias `pkgs` to
`legacyPackages.${info.currentSystem}` (if that attribute is defined):

```nix
info: final: prev:
if prev ? legacyPackages
   && prev.legacyPackages ? ${info.currentSystem}
then
{
  pkgs = prev.legacyPackages.${info.currentSystem};
}
else
{ }
```

Here's a more elaborate `repl-overlay`, which provides the following
variables:
- The original, unmodified variables are aliased to `original`.
- `legacyPackages.${system}` (if it exists) or `packages.${system}`
  (otherwise) is aliased to `pkgs`.
- All attribute set variables with a `${system}` attribute are
  abbreviated in the same manner; e.g. `devShells.${system}` is
  shortened to `devShells`.

For example, the following attribute set:

```nix
info: final: attrs: let
  # Equivalent to nixpkgs `lib.optionalAttrs`.
  optionalAttrs = predicate: attrs:
    if predicate
    then attrs
    else {};

  # If `attrs.${oldName}.${info.currentSystem}` exists, alias `${newName}` to
  # it.
  collapseRenamed = oldName: newName:
    optionalAttrs (builtins.hasAttr oldName attrs
      && builtins.hasAttr info.currentSystem attrs.${oldName})
    {
      ${newName} = attrs.${oldName}.${info.currentSystem};
    };

  # Alias `attrs.${oldName}.${info.currentSystem} to `${newName}`.
  collapse = name: collapseRenamed name name;

  # Alias all `attrs` keys with an `${info.currentSystem}` attribute.
  collapseAll =
    builtins.foldl'
    (prev: name: prev // collapse name)
    {}
    (builtins.attrNames attrs);
in
  # Preserve the original bindings as `original`.
  (optionalAttrs (! attrs ? original)
    {
      original = attrs;
    })
  // (collapseRenamed "packages" "pkgs")
  // (collapseRenamed "legacyPackages" "pkgs")
  // collapseAll
```

## doc (lix 2.96.0)

A list of files containing Nix expressions that can be used to add
default bindings to [`nix
repl`](https://docs.lix.systems/manual/lix/stable/command-ref/new-cli/nix3-repl.html) sessions.

Each file is called with three arguments:
1. An [attribute set](https://docs.lix.systems/manual/lix/stable/language/values.html#attribute-set)
   containing at least a
   [`currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem)
   attribute (this is identical to
   [`builtins.currentSystem`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-currentSystem),
   except that it's available in
   [`pure-eval`](https://docs.lix.systems/manual/lix/stable/command-ref/conf-file.html#conf-pure-eval)
   mode).
2. The final top-level bindings produced by calling all
   `repl-overlays`.
3. The top-level bindings produced by the previous `repl-overlays`
   value (or the default top-level bindings).

For example, the following file would alias `pkgs` to
`legacyPackages.${info.currentSystem}` (if that attribute is defined):

```nix
info: final: prev:
if prev ? legacyPackages
   && prev.legacyPackages ? ${info.currentSystem}
then
{
  pkgs = prev.legacyPackages.${info.currentSystem};
}
else
{ }
```

Here's a more elaborate `repl-overlay`, which provides the following
variables:
- The original, unmodified variables are aliased to `original`.
- `legacyPackages.${system}` (if it exists) or `packages.${system}`
  (otherwise) is aliased to `pkgs`.
- All attribute set variables with a `${system}` attribute are
  abbreviated in the same manner; e.g. `devShells.${system}` is
  shortened to `devShells`.

For example, the following attribute set:

```nix
info: final: attrs: let
  # Equivalent to nixpkgs `lib.optionalAttrs`.
  optionalAttrs = predicate: attrs:
    if predicate
    then attrs
    else {};

  # If `attrs.${oldName}.${info.currentSystem}` exists, alias `${newName}` to
  # it.
  collapseRenamed = oldName: newName:
    optionalAttrs (builtins.hasAttr oldName attrs
      && builtins.hasAttr info.currentSystem attrs.${oldName})
    {
      ${newName} = attrs.${oldName}.${info.currentSystem};
    };

  # Alias `attrs.${oldName}.${info.currentSystem} to `${newName}`.
  collapse = name: collapseRenamed name name;

  # Alias all `attrs` keys with an `${info.currentSystem}` attribute.
  collapseAll =
    builtins.foldl'
    (prev: name: prev // collapse name)
    {}
    (builtins.attrNames attrs);
in
  # Preserve the original bindings as `original`.
  (optionalAttrs (! attrs ? original)
    {
      original = attrs;
    })
  // (collapseRenamed "packages" "pkgs")
  // (collapseRenamed "legacyPackages" "pkgs")
  // collapseAll
```

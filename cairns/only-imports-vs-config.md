+++
name = "only-imports-vs-config"
description = "In the NixOS module system `imports` is resolved before `config`, so lib.mkIf cannot gate an import list; specialArgs are available at that stage, and the usual alternative is importing everything and gating with enable options."
type = "reference"
tags = ["nix", "module-system", "imports", "mkIf", "specialArgs", "fileset", "enable-options"]
related = []
status = "migrated"
verified = 2026-08-15
+++

## The rule

**`imports` is resolved before `config` is.** The module system has to walk the import graph to know which modules exist at all, and only then evaluates and merges their `config`. So:

```nix
# THIS DOES NOTHING USEFUL
imports = lib.mkIf cond [ ./a.nix ./b.nix ];
```

is not a weaker gate. It is not a gate. There is no phase at which the condition can be consulted, because the list has to be resolved first.

`lib.mkIf` gates **state**. Nothing gates **membership** except deciding the list before the module system starts.

## What can decide imports

`specialArgs` are available while `imports` is being resolved; evaluated `config` is not. A condition computed from static data passed in through `specialArgs` (for example a host name or system string) can therefore choose an import list with a plain Nix `if`, with no `mkIf` and no laziness trick. A condition keyed on evaluated `config` never can. Keying on static data also keeps the selection out of module-system recursion.

This can gate a whole directory subtree: a module imports a directory only when the static data matches, and the parent list subtracts that subtree (for example with `lib.fileset.difference`) so nothing is imported twice.

Gating each file with `mkIf` would work for state, but would still import every file, leaving every option declaration and assertion live on a host that does not want the feature. Membership and state are different questions.

## Side effect: list reordering moves derivations

`difference` reorders the module list, and that is visible in derivations. A derivation can shift because a tmpfiles.d file contains identical rules as a set but emitted in a different order. If a derivation moves after a refactor and nothing semantic changed, check list ordering before hunting for something real.

The same effect appears from nesting. Wrapping a module as `{ _file; key; imports = [ m.module ]; }` can move the derivation: the system-path packages are the same as a set, in a different order, because nesting a module one level deeper reorders list merges. The alternative is to set `_file` and `key` on the module's own result instead of wrapping it:

`lib.setFunctionArgs (args: mod args // loc) (lib.functionArgs mod)`

This works because `unifyModuleSyntax` reads `_file` and `key` off the applied module (read in `lib/modules.nix` of the nixpkgs revision in use), and the option declarations still report the original file. Prove it in a scratch copy before use.

## Alternative: import everything, gate with enable options

Every module is imported on every host. A module declares `options.<ns>.<name>.enable` and sets its config under `lib.mkIf config.<ns>.<name>.enable`. Where the underlying thing already has an enable option (a `services.*` or `programs.*` module), the feature gates on that instead. Groups of features can be modules that declare their own enable and, when on, set their features' enables with `mkDefault`. A host turns a group on and can still turn any single feature back off, which a gate inside the module could not allow.

Costs and checks:

- Options now exist on every host, so setting an option for a feature the host does not want is a quiet no-op, where import-time gating gives "option does not exist".
- Upstream modules imported unconditionally must be inert while their own enable is off. That has to be verified from their source.
- To measure the payoff, evaluate the system and user package lists with the group on and off and compare.
- Reorder-only changes move derivations, so prove them with a token-multiset comparison instead of looking for a semantic cause.

+++
name = "nix-lib-fixedpoints-makeextensible"
description = "lib.fixedPoints.makeExtensible -- Create an overridable, recursive attribute set."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-fixedpoints-makeextensible", "lib-makeextensible"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.fixedPoints.makeExtensible

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/fixed-points.nix:433` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.makeExtensible`

noogle: https://noogle.dev/f/lib/fixedPoints/makeExtensible/

Create an overridable, recursive attribute set. For example:

```
nix-repl> obj = makeExtensible (final: { })

nix-repl> obj
{ __unfix__ = «lambda»; extend = «lambda»; }

nix-repl> obj = obj.extend (final: prev: { foo = "foo"; })

nix-repl> obj
{ __unfix__ = «lambda»; extend = «lambda»; foo = "foo"; }

nix-repl> obj = obj.extend (final: prev: { foo = prev.foo + " + "; bar = "bar"; foobar = final.foo + final.bar; })

nix-repl> obj
{ __unfix__ = «lambda»; bar = "bar"; extend = «lambda»; foo = "foo + "; foobar = "foo + bar"; }
```

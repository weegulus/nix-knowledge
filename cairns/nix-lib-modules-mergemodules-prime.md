+++
name = "nix-lib-modules-mergemodules-prime"
description = "lib.modules.mergeModules' -- mergeModules' lib.modules.mergeModules' Docs pulled from | This Revision | 16 minutes ago Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mergemodules-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mergeModules'

source: https://noogle.dev/f/lib/modules/mergeModules'/ (fetched 2026-12-08T03:43:01Z, noogle's nixpkgs master, not the pin this reference was generated from)

### mergeModules'

## lib.modules.mergeModules'

Docs pulled from | This Revision | 16 minutes ago

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

### Aliases

- lib.mergeModules'

### Implementation

The following is the current implementation of this function.

```
prefix: modules: configs:
    let
      # an attrset 'name' => results from all submodules that declare ‘name’.
      resultsByName =
        zipAttrsWith
          (
            name: decls:
            # We're descending into attribute ‘name’.
            # Fast path for the overwhelmingly common case: a single option declaration.
            if length decls == 1 && (head decls).options._type or null == "option" then
              {
                matchedOptions = evalSingleOptionDecl (prefix ++ [ name ]) (head decls) (
                  rawDefinitionsByName.${name} or [ ]
                );
              }
            else
              let
                loc = prefix ++ [ name ];
                isOptionDecl =
                  m:
                  m.options ? _type
                  && (m.options._type == "option" || throwDeclarationTypeError loc m.options._type m._file);
              in
              if all isOptionDecl decls then
                {
                  matchedOptions = evalOptionValue loc (mergeOptionDecls loc decls) (
                    rawDefinitionsByName.${name} or [ ]
                  );
                }
              # This may look like duplicate computations are performed,
              # but testing with a minimal NixOS config (defined below):
              #
              # 1. In 87% of cases, the fast path above applies
              # 2. In 12% of cases, there's only one decl and we short-circuit
              # 3. In another 1% of cases, we loop again and short-circuit when
              #    any isOptionDecl decls` fails
              # 4. In the final case, we pass the `any` and have to refilter.
              #    This only triggers in 2 of the 50000 calls to this function.
              #
              # The minimal config was defined with this expression:
              #
              # let nixos = import ./nixos/lib/eval-config.nix {
              #   modules = [
              #     ./nixos/modules/profiles/minimal.nix
              #     {
              #       fileSystems."/" = {
              #         device = "/dev/sda1";
              #         fsType = "ext4";
              #       };
              #       boot.loader.grub.devices = [ "/dev/sda" ];
              #     }
              #   ];
              # }; in nixos.config.system.build.toplevel
              else if length decls != 1 && any isOptionDecl decls then
                let
                  optionDecls = filter isOptionDecl decls;
                in
                if
                  all (x: x.options.type.name or null == "submodule") optionDecls
                # Raw options can only be merged into submodules. Merging into
                # attrsets might be nice, but ambiguous. Suppose we have
                # attrset as a `attrsOf submodule`. User declares option
                # attrset.foo.bar, this could mean:
                #  a. option `bar` is only available in `attrset.foo`
                #  b. option `foo.bar` is available in all `attrset.*`
                #  c. reject and require "<name>" as a reminder that it behaves like (b).
                #  d. magically combine (a) and (c).
                # All of the above are merely syntax sugar though.
                then
                  {
                    matchedOptions = evalOptionValue loc (mergeOptionDecls loc (map optionTreeToOption decls)) (
                      rawDefinitionsByName.${name} or [ ]
                    );
                  }
                else
                  let
                    nonOptions = filter (m: m.options._type or null != "option") decls;
                  in
                  throw "The option `${showOption loc}' in module `${(head optionDecls)._file}' would be a parent of the following options, but its type `${
                    (head optionDecls).options.type.description or "<no description>"
                  }' does not support nested options.\n${showRawDecls loc nonOptions}"
              else
                let
                  # The definitions of 'name' with properties pushed down one level.
                  nested = mergeModules' loc decls (
                    if rawDefinitionsByName ? ${name} then pushDownDefinitions rawDefinitionsByName.${name} else [ ]
                  );
                in
                {
                  matchedOptions = nested.matchedOptions;
                  # Prefix here rather than in the parent, so that the parent can
                  # concatenate the (mostly empty) lists without a function call per name.
                  unmatchedDefns =
                    if nested.unmatchedDefns == [ ] then
                      [ ]
                    else
                      map (def: def // { prefix = [ name ] ++ def.prefix; }) nested.unmatchedDefns;
                }
          )
          (
            map (
              { _file, options, ... }:
              if !(isAttrs options) then
                throw ''
                  An option declaration for `${concatStringsSep "." prefix}' has type
                  `${typeOf options}' rather than an attribute set.
                  Did you mean to define this outside of `options'?
                ''
              else
                mapAttrs (n: option: {
                  inherit _file;
                  pos = unsafeGetAttrPos n options;
                  options = option;
                }) options
            ) modules
          );

      # extract the definitions for each loc
      rawDefinitionsByName = zipAttrs (
        map (
          { file, value }:
          if isAttrs value then
            mapAttrs (n: v: {
              inherit file;
              value = v;
            }) value
          else
            throw (
              messages.non_attrs_config {
                inherit file prefix;
                config = value;
              }
            )
        ) configs
      );
    in
    {
      matchedOptions = mapAttrs (n: v: v.matchedOptions) resultsByName;

      unmatchedDefns =
        if configs == [ ] then
          # When no config values exist, there can be no unmatched config, so
          # we short circuit and avoid evaluating more _options_ than necessary.
          [ ]
        else
          let
            # Definitions for the current prefix that don't have a matching option
            rawUnmatched = removeAttrs rawDefinitionsByName (attrNames resultsByName);
          in
          if rawUnmatched == { } then
            concatLists (catUnmatched (attrValues resultsByName))
          else
            # Interleave by name, to keep the order stable.
            concatLists (
              attrValues (
                mapAttrs (n: v: v.unmatchedDefns or [ ]) resultsByName
                # Set this so we know when the definition first left unmatched territory
                // mapAttrs (name: map (def: def // { prefix = [ name ]; })) rawUnmatched
              )
            );
    }

```

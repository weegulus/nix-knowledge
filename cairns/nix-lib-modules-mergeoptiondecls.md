+++
name = "nix-lib-modules-mergeoptiondecls"
description = "lib.modules.mergeOptionDecls -- Merge multiple option declarations into a single declaration."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mergeoptiondecls", "lib-mergeoptiondecls"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mergeOptionDecls

source: https://noogle.dev/f/lib/modules/mergeOptionDecls/ (fetched 2026-12-08T03:43:03Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeOptionDecls`

### mergeOptionDecls

## lib.modules.mergeOptionDecls

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Merge multiple option declarations into a single declaration. In general, there should be only one declaration of each option. The exception is the ‘options’ attribute, which specifies sub-options. These can be specified multiple times to allow one module to add sub-options to an option declared somewhere else (e.g. multiple modules define sub-options for ‘fileSystems’).

'loc' is the list of attribute names where the option is located.

'opts' is a list of modules. Each module has an options attribute which correspond to the definition of 'loc' in 'opt.file'.

The submodules of all declarations are substituted into the merged option's type, as by `fixupOptionType`.

### Inputs

`loc`

1. Function argument

`opts`

2. Function argument

##### Noogle detected

### Aliases

- lib.mergeOptionDecls

### Implementation

The following is the current implementation of this function.

```
mergeOptionDecls =
    loc: decls:
    fixupOptionType loc (
      foldl'
        (
          res:
          {
            options,
            _file,
            pos ? null,
            ...
          }:
          let
            typeSet =
              if res ? type && options ? type then
                let
                  mergedType = res.type.typeMerge options.type.functor;
                in
                if mergedType != null then
                  {
                    type = mergedType;
                  }
                else
                  # Keep in sync with the same error below!
                  throw
                    "The option `${showOption loc}' in `${_file}' is already declared in ${showFiles res.declarations}."
              else
                { };
          in
          if
            (res ? default && options ? default)
            || (res ? example && options ? example)
            || (res ? description && options ? description)
            || (res ? apply && options ? apply)
          then
            # Keep in sync with the same error above!
            throw
              "The option `${showOption loc}' in `${_file}' is already declared in ${showFiles res.declarations}."
          else
            options
            // res
            // {
              declarations = res.declarations ++ [ _file ];
              # In the case of modules that are generated dynamically, we won't
              # have exact declaration lines; fall back to just the file being
              # evaluated.
              declarationPositions =
                res.declarationPositions
                ++ (
                  if pos != null then
                    [ pos ]
                  else
                    [
                      {
                        file = _file;
                        line = null;
                        column = null;
                      }
                    ]
                );
              options =
                if options.type.getSubModules or null != null then
                  map (setDefaultModuleLocation _file) options.type.getSubModules ++ res.options
                else
                  res.options;
            }
            // typeSet
        )
        {
          inherit loc;
          declarations = [ ];
          declarationPositions = [ ];
          options = [ ];
        }
        decls
    );

```

+++
name = "nix-lib-modules-evaloptionvalue"
description = "lib.modules.evalOptionValue -- Merge all the definitions of an option to produce the final config value."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-evaloptionvalue", "lib-evaloptionvalue"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.evalOptionValue

source: https://noogle.dev/f/lib/modules/evalOptionValue/ (fetched 2026-12-08T03:42:44Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.evalOptionValue`

### evalOptionValue

## lib.modules.evalOptionValue

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Merge all the definitions of an option to produce the final config value.

### Inputs

`loc`

1. Function argument

`opt`

2. Function argument

`defs`

3. Function argument

##### Noogle detected

### Aliases

- lib.evalOptionValue

### Implementation

The following is the current implementation of this function.

```
evalOptionValue =
    loc: opt: defs:
    let
      # Add in the default value for this option, if any.
      defs' =
        if opt ? default then
          [
            {
              file = head opt.declarations;
              value = mkOptionDefault opt.default;
            }
          ]
          ++ defs
        else
          defs;

      # Handle properties, check types, and merge everything together.
      res =
        if opt.readOnly or false && length defs' > 1 then
          throwReadOnly loc opt.type defs'
        else
          mergeDefinitions loc opt.type defs';
    in
    (
      if opt.type.deprecationMessage != null then
        warn "The type `types.${opt.type.name}' of option `${showOption loc}' defined in ${showFiles opt.declarations} is deprecated. ${opt.type.deprecationMessage}" opt
      else
        opt
    )
    // {
      value = addErrorContext "while evaluating the option `${showOption loc}':" (
        # Apply the 'apply' function to the merged value. This allows options to
        # yield a value computed from the definitions
        if opt ? apply then opt.apply res.mergedValue else res.mergedValue
      );
      highestPrio = res.defsFinal'.highestPrio;
      definitions = catValues res.defsFinal;
      files = catFiles res.defsFinal;
      definitionsWithLocations = res.defsFinal;
      isDefined = res.isDefined;
      valueMeta = res.checkedAndMerged.valueMeta;
      # This allows options to be correctly displayed using `${options.path.to.it}`
      __toString = _: showOption loc;
    };

```

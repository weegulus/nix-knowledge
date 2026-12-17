+++
name = "nix-lib-modules-mergedefinitions"
description = "lib.modules.mergeDefinitions -- Merge definitions of a value of a given type."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-mergedefinitions", "lib-mergedefinitions"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.mergeDefinitions

source: https://noogle.dev/f/lib/modules/mergeDefinitions/ (fetched 2026-12-08T03:42:59Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `lib.mergeDefinitions`

### mergeDefinitions

## lib.modules.mergeDefinitions

Docs pulled from | This Revision | 16 minutes ago

##### Nixpkgs manual

Merge definitions of a value of a given type.

##### Noogle detected

### Aliases

- lib.mergeDefinitions

### Implementation

The following is the current implementation of this function.

```
mergeDefinitions = loc: type: defs: rec {
    defsFinal' =
      # Fast path: the overwhelming majority of options have exactly one
      # definition whose value carries no property wrapper
      # (mkIf/mkMerge/mkOverride/mkOrder/definition). In that case the
      # discharge/filter/sort pipeline below is a no-op but still allocates
      # several intermediate lists and closures. Detect it up front and hand the
      # original singleton straight to the type merge.
      if
        length defs == 1
        && addErrorContext "while evaluating definitions from `${(head defs).file}':" (
          !(head defs).value ? _type
        )
      then
        {
          values = defs;
          highestPrio = defaultOverridePriority;
        }
      else
        let
          # Process mkMerge and mkIf properties.
          defsNormalized = concatMap (
            { file, value, ... }@def:
            addErrorContext "while evaluating definitions from `${file}':" (
              if value ? _type then
                map (
                  v:
                  if v._type or null == "definition" then
                    v
                  else
                    {
                      inherit file;
                      value = v;
                    }
                ) (dischargeProperties value)
              else
                [
                  def
                ]
            )
          ) defs;

          # Process mkOverride properties.
          defsFiltered = filterOverrides' defsNormalized;
        in
        {
          values =
            # Sort mkOrder properties.
            if any (def: def.value._type or "" == "order") defsFiltered.values then
              sortProperties defsFiltered.values
            else
              defsFiltered.values;
          highestPrio = defsFiltered.highestPrio;
        };
    defsFinal = defsFinal'.values;

    # Type-check the remaining definitions, and merge them. Or throw if no definitions.
    mergedValue =
      if isDefined then
        if type.merge ? v2 then
          # check and merge share the same closure
          # .headError is either not-present, null, or a string describing the error
          if checkedAndMerged.headError or null != null then
            throw "A definition for option `${showOption loc}' is not of type `${type.description}'. TypeError: ${checkedAndMerged.headError.message}"
          else
            checkedAndMerged.value
        else if all (def: type.check def.value) defsFinal then
          type.merge loc defsFinal
        else
          let
            allInvalid = filter (def: !type.check def.value) defsFinal;
          in
          throw "A definition for option `${showOption loc}' is not of type `${type.description}'. Definition values:${showDefs allInvalid}"
      else if type.emptyValue ? value then
        type.emptyValue.value
      else
        # (nixos-option detects this specific error message and gives it special
        # handling.  If changed here, please change it there too.)
        throw
          "The option `${showOption loc}' was accessed but has no value defined. Try setting the option.";

    checkedAndMerged =
      (
        # This function (which is immediately applied) checks that type.merge
        # returns the proper attrset.
        # Once use of the merge.v2 feature has propagated, consider removing this
        # for an estimated one thousandth performance improvement (NixOS by nr.thunks).
        {
          headError,
          value,
          valueMeta,
        }@args:
        args
      )
        (
          if type.merge ? v2 then
            if type.check.isV2MergeCoherent or false then
              let
                r = type.merge.v2 {
                  inherit loc;
                  defs = defsFinal;
                };
              in
              r
              // {
                valueMeta = r.valueMeta // {
                  _internal = {
                    inherit type;
                  };
                };
              }
            else
              throwNoV2MergeCoherence loc type
          else
            {
              headError = null;
              value = mergedValue;
              valueMeta = { };
            }
        );

    isDefined = defsFinal != [ ];

    optionalValue = if isDefined then { value = mergedValue; } else { };
  };

```

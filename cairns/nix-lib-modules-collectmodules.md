+++
name = "nix-lib-modules-collectmodules"
description = "lib.modules.collectModules -- collectModules lib.modules.collectModules Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-modules-collectmodules"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.modules.collectModules

source: https://noogle.dev/f/lib/modules/collectModules/ (fetched 2026-12-08T03:42:39Z, noogle's nixpkgs master, not the pin this reference was generated from)

### collectModules

## lib.modules.collectModules

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

-

Improve position tracking

Contribute to Noogle

##### Noogle detected

### Implementation

The following is the current implementation of this function.

```
modulesPath: initialModules: args:
    let
      applyModuleArgs' = applyModuleArgs args;

      # loadModule :: (m: Module) -> (fallbackKey: String) -> (fallbackFile: String) -> LoadedModule
      #
      # Like unifyModuleSyntax, but also imports paths and calls functions if necessary
      # Partially applied where possible, to save on function calls.
      loadModule =
        m:
        if isFunction m then
          fallbackKey: unifyModuleSyntax' (applyModuleArgs' fallbackKey m) fallbackKey
        else if isAttrs m then
          if m._type or "module" == "module" then
            unifyModuleSyntax' m
          else if m._type == "if" || m._type == "override" then
            loadModule { config = m; }
          else
            fallbackKey: fallbackFile:
            throw (
              messages.not_a_module {
                inherit fallbackFile;
                value = m;
                _type = m._type;
                expectedClass = class;
                prefix = args._prefix;
              }
            )
        else if isList m then
          fallbackKey: fallbackFile:
          let
            defs = [
              {
                file = fallbackFile;
                value = m;
              }
            ];
          in
          throw "Module imports can't be nested lists. Perhaps you meant to remove one level of lists? Definitions: ${showDefs defs}"
        else
          _: _:
          let
            contents = import m;
            path = (toString m);
          in
          unifyModuleSyntax' (
            if isFunction contents then applyModuleArgs' path contents else contents
          ) path path;

      throwClassMismatch =
        m:
        throw ''
          The module `${m._file or m.key}` (class: ${lib.strings.escapeNixString m._class}) cannot be imported into a module evaluation that expects class ${lib.strings.escapeNixString class}.

          Help:
          - Ensure that you are importing the correct module.
          - Verify that the module's `_class`, ${lib.strings.escapeNixString m._class} matches the expected `class` ${lib.strings.escapeNixString class}.
          - If you are using a custom class, make sure it is correctly defined and used consistently across your modules.
        '';

      # isDisabled :: String -> [ { disabled, file } ] -> StructuredModule -> bool
      #
      # Figures out whether a `StructuredModule` is disabled.
      isDisabled =
        modulesPath: disabledList:
        let
          moduleKey =
            file: m:
            if isString m then
              if substring 0 1 m == "/" then m else toString modulesPath + "/" + m

            else if isConvertibleWithToString m then
              if m ? key && m.key != toString m then
                throw "Module `${file}` contains a disabledModules item that is an attribute set that can be converted to a string (${toString m}) but also has a `.key` attribute (${m.key}) with a different value. This makes it ambiguous which module should be disabled."
              else
                toString m

            else if m ? key then
              m.key

            else if isAttrs m then
              throw "Module `${file}` contains a disabledModules item that is an attribute set, presumably a module, that does not have a `key` attribute. This means that the module system doesn't have any means to identify the module that should be disabled. Make sure that you've put the correct value in disabledModules: a string path relative to modulesPath, a path value, or an attribute set with a `key` attribute."
            else
              throw "Each disabledModules item must be a path, string, or a attribute set with a key attribute, or a value supported by toString. However, one of the disabledModules items in `${toString file}` is none of that, but is of type ${typeOf m}.";

          disabledKeys = concatMap ({ file, disabled }: map (moduleKey file) disabled) disabledList;
        in
        structuredModule: elem structuredModule.key disabledKeys;

      /**
        Collects all modules recursively into a `[ StructuredModule ]` and a list of disabled modules:

          {
            disabled = [ <list of disabled modules> ];
            # All modules of the main module list
            modules = [
              {
                key = <key1>;
                module = <module for key1>;
                # All modules imported by the module for key1
                modules = [
                  {
                    key = <key1-1>;
                    module = <module for key1-1>;
                    # All modules imported by the module for key1-1
                    modules = [ ... ];
                  }
                  ...
                ];
              }
              ...
            ];
          }
      */
      collectStructuredModules =
        {
          _file,
          key,
          imports,
          ...
        }:
        let
          modules = genList (
            i:
            let
              module = loadModule (elemAt imports i) "${key}:anon-${toString (i + 1)}" _file;
            in
            if class != null && module._class != null && module._class != class then
              throwClassMismatch module
            else if module.imports == [ ] then
              # can't recurse deeper
              {
                key = module.key;
                module = module;
                modules = [ ];
                ${if module.disabledModules != [ ] then "disabled" else null} = [
                  {
                    file = module._file;
                    disabled = module.disabledModules;
                  }
                ];
              }
            else
              let
                collectedImports = collectStructuredModules module;
              in
              {
                key = module.key;
                module = module;
                modules = collectedImports.modules;
                disabled =
                  if module.disabledModules != [ ] then
                    [
                      {
                        file = module._file;
                        disabled = module.disabledModules;
                      }
                    ]
                    ++ collectedImports.disabled
                  else
                    collectedImports.disabled;
              }
          ) (length imports);
        in
        {
          disabled = concatLists (catDisabled modules);
          inherit modules;
        };

      # filterModules :: String -> { disabled, modules } -> [ Module ]
      #
      # Filters a structure as emitted by collectStructuredModules by removing all disabled
      # modules recursively. It returns the final list of unique-by-key modules
      filterModules =
        modulesPath:
        { disabled, modules }:
        let
          isDisabledModule = isDisabled modulesPath disabled;
          keyFilter = filter (attrs: !isDisabledModule attrs);
        in
        catModules (
          genericClosure (
            if disabled == [ ] then
              {
                startSet = modules;
                operator = attrs: attrs.modules;
              }
            else
              {
                startSet = keyFilter modules;
                operator = attrs: keyFilter attrs.modules;
              }
          )
        );

      toGraph =
        modulesPath:
        { disabled, modules }:
        let
          isDisabledModule = isDisabled modulesPath disabled;

          toModuleGraph = structuredModule: {
            disabled = isDisabledModule structuredModule;
            key = structuredModule.key;
            file = structuredModule.module._file;
            imports = map toModuleGraph structuredModule.modules;
          };
        in
        map toModuleGraph (filter (x: x.key != "lib/modules.nix") modules);
    in
    {
      modules = filterModules modulesPath (collectStructuredModules {
        _file = unknownModule;
        key = "";
        imports = initialModules;
      });
      # Intentionally not shared with `modules` above: this allows
      # the return value of `collectStructuredModules`
      # to be garbage collected after `filterModules` returns.
      graph = toGraph modulesPath (collectStructuredModules {
        _file = unknownModule;
        key = "";
        imports = initialModules;
      });
    }

```

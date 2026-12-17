---
source: cairns/lix-man-language-operators-experimental-function-piping.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-language-operators-experimental-function-piping

> lix 2.96.0 manual, language/operators.md: \[Experimental\] Function piping -- *This language feature is still experimental and may change at any time.

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/language/operators.md`

## \[Experimental\] Function piping

*This language feature is still experimental and may change at any time. Enable `--extra-experimental-features pipe-operator` to use it.*

Pipes are a dedicated operator for function application, but with reverse order and a lower binding strength.
This allows you to chain function calls together in way that is more natural to read and requires less parentheses.

`a |> f b |> g` is equivalent to `g (f b a)`.
`g <| f b <| a` is equivalent to `g (f b a)`.

Example code snippet:

```nix
defaultPrefsFile = defaultPrefs
  |> lib.mapAttrsToList (
    key: value: ''
      // ${value.reason}
      pref("${key}", ${builtins.toJSON value.value});
    ''
  )
  |> lib.concatStringsSep "\n"
  |> pkgs.writeText "nixos-default-prefs.js";
```

Note how `mapAttrsToList` is called with two arguments (the lambda and `defaultPrefs`),
but moving the last argument in front of the rest improves the reading flow.
This is common for functions with long first argument, including all `map`-like functions.

[Function piping]: #experimental-function-piping

## Related cairns

- [[nix-reference]]

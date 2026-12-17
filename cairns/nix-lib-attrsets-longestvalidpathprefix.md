+++
name = "nix-lib-attrsets-longestvalidpathprefix"
description = "lib.attrsets.longestValidPathPrefix -- Returns the longest prefix of an attribute path that refers to an existing attribute in a nesting of attribute sets."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-attrsets-longestvalidpathprefix"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.attrsets.longestValidPathPrefix

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/attrsets.nix:225` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/attrsets/longestValidPathPrefix/

Returns the longest prefix of an attribute path that refers to an existing attribute in a nesting of attribute sets.

Can be used after [`mapAttrsRecursiveCond`](#function-library-lib.attrsets.mapAttrsRecursiveCond) to apply a condition,
although this will evaluate the predicate function on sibling attributes as well.

Note that the empty attribute path is valid for all values, so this function only throws an exception if any of its inputs does.

**Laws**:
1.  ```nix
    attrsets.longestValidPathPrefix [] x == []
    ```

2.  ```nix
    hasAttrByPath (attrsets.longestValidPathPrefix p x) x == true
    ```

# Inputs

`attrPath`

: A list of strings representing the longest possible path that may be returned.

`v`

: The nested attribute set to check.

# Type

```
longestValidPathPrefix :: [String] -> AttrSet -> [String]
```

# Examples
:::{.example}
## `lib.attrsets.longestValidPathPrefix` usage example

```nix
x = { a = { b = 3; }; }
attrsets.longestValidPathPrefix ["a" "b" "c"] x
=> ["a" "b"]
attrsets.longestValidPathPrefix ["a"] x
=> ["a"]
attrsets.longestValidPathPrefix ["z" "z"] x
=> []
attrsets.longestValidPathPrefix ["z" "z"] (throw "no need")
=> []
```

:::

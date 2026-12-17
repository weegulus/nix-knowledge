+++
name = "nix-lib-lists-groupby-prime"
description = "lib.lists.groupBy' -- Splits the elements of a list into many lists, using the return value of a predicate."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-lists-groupby-prime"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# lib.lists.groupBy'

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/lists.nix:1023` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

noogle: https://noogle.dev/f/lib/lists/groupBy'/

Splits the elements of a list into many lists, using the return value of a predicate.
Predicate should return a string which becomes keys of attrset `groupBy` returns.
`groupBy'` allows to customise the combining function and initial value

# Inputs

`op`

: 1\. Function argument

`nul`

: 2\. Function argument

`pred`

: 3\. Function argument

`lst`

: 4\. Function argument

# Type

```
groupBy' :: (a -> b -> a) -> a -> (b -> String) -> [b] -> { [String] :: a }
```

# Examples
:::{.example}
## `lib.lists.groupBy'` usage example

```nix
groupBy (x: boolToString (x > 2)) [ 5 1 2 3 4 ]
=> { true = [ 5 3 4 ]; false = [ 1 2 ]; }
groupBy (x: x.name) [ {name = "icewm"; script = "icewm &";}
                      {name = "xfce";  script = "xfce4-session &";}
                      {name = "icewm"; script = "icewmbg &";}
                      {name = "mate";  script = "gnome-session &";}
                    ]
=> { icewm = [ { name = "icewm"; script = "icewm &"; }
               { name = "icewm"; script = "icewmbg &"; } ];
     mate  = [ { name = "mate";  script = "gnome-session &"; } ];
     xfce  = [ { name = "xfce";  script = "xfce4-session &"; } ];
   }

groupBy' builtins.add 0 (x: boolToString (x > 2)) [ 5 1 2 3 4 ]
=> { true = 12; false = 3; }
```

:::

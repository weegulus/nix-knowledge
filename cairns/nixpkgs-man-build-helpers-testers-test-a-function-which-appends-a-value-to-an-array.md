+++
name = "nixpkgs-man-build-helpers-testers-test-a-function-which-appends-a-value-to-an-array"
description = "nixpkgs manual, build-helpers/testers.chapter.md: Test a function which appends a value to an array --"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-manual"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/doc/build-helpers/testers.chapter.md`

# Test a function which appends a value to an array

```nix
testers.testEqualArrayOrMap {
  name = "test-function-add-cowbell";
  valuesArray = [
    "cowbell"
    "cowbell"
  ];
  expectedArray = [
    "cowbell"
    "cowbell"
    "cowbell"
  ];
  script = ''
    addCowbell() {
      local -rn arrayNameRef="$1"
      arrayNameRef+=( "cowbell" )
    }

    nixLog "appending all values in valuesArray to actualArray"
    for value in "''${valuesArray[@]}"; do
      actualArray+=( "$value" )
    done

    nixLog "applying addCowbell"
    addCowbell actualArray
  '';
}
```

:::

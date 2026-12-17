---
source: cairns/nix-lib-strings-filecontents.md
tags: [nix-ref-generated, nix-ref-lib, lib-strings-filecontents, lib-filecontents]
type: reference
status: active
verified: 2026-12-08
---

> lib.strings.fileContents -- Read the contents of a file removing the trailing \n Inputs `file` : 1\.

# lib.strings.fileContents

source: `/nix/store/xpjy18nhr4hlc8raq6d2jj9gl6nvv3sc-source/lib/strings.nix:2927` (nixpkgs 27.05pre1131287.78cc855faf43, the nixpkgs pin this reference was generated from)

aliases: `lib.fileContents`

noogle: https://noogle.dev/f/lib/strings/fileContents/

Read the contents of a file removing the trailing \n

# Inputs

`file`
: 1\. Function argument

# Type

```
fileContents :: Path -> String
```

# Examples
:::{.example}
## `lib.strings.fileContents` usage example

```nix
$ echo "1.0" > ./version

fileContents ./version
=> "1.0"
```

:::

## Related cairns

- [[nix-reference]]

+++
name = "nix-pkgs-fetchpatch2"
description = "pkgs.fetchpatch2 -- fetchpatch2 pkgs.fetchpatch2 Functor Docs pulled from | This Revision | 16 minutes ago Applied 1 times Contribute Enhance the ecosystem with your expertise!"
type = "reference"
tags = ["nix-ref-generated", "nix-ref-noogle", "pkgs-fetchpatch2"]
related = ["nix-reference"]
status = "active"
verified = "2026-12-08"
+++

# pkgs.fetchpatch2

source: https://noogle.dev/f/pkgs/fetchpatch2/ (fetched 2026-12-08T04:03:26Z, noogle's nixpkgs master, not the pin this reference was generated from)

### fetchpatch2

## pkgs.fetchpatch2

Functor

Docs pulled from | This Revision | 16 minutes ago

###### Applied 1 times

Contribute

Enhance the ecosystem with your expertise! Contribute to fill the gaps in documentation. Your input can make a difference.

-

Write API documentation for this function

Learn how to write documentation

##### Noogle detected

This is a Functor

Learn about functors

### Implementation

The following is the current implementation of this function.

```
{
  relative ? null,
  stripLen ? 0,
  decode ? "cat", # custom command to decode patch e.g. base64 -d
  extraPrefix ? null,
  excludes ? [ ],
  includes ? [ ],
  hunks ? [ ],
  revert ? false,
  postFetch ? "",
  nativeBuildInputs ? [ ],
  ...
}@args:
let
  args' =
    if relative != null then
      {
        stripLen = 1 + lib.length (lib.splitString "/" relative) + stripLen;
        extraPrefix = lib.optionalString (extraPrefix != null) extraPrefix;
      }
    else
      {
        inherit stripLen extraPrefix;
      };
in
let
  inherit (args') stripLen extraPrefix;
in
if excludes != [ ] && includes != [ ] then
  throw "fetchpatch: cannot use excludes and includes simultaneously"
else
  fetchurl (
    {
      nativeBuildInputs = [ patchutils ] ++ nativeBuildInputs;
      postFetch = ''
        tmpfile="$TMPDIR/patch"

        if [ ! -s "$out" ]; then
          echo "error: Fetched patch file '$out' is empty!" 1>&2
          exit 1
        fi

        set +e
        ${decode} < "$out" > "$tmpfile"
        if [ $? -ne 0 ] || [ ! -s "$tmpfile" ]; then
            echo 'Failed to decode patch with command "'${lib.escapeShellArg decode}'"' >&2
            echo 'Fetched file was (limited to 128 bytes):' >&2
            od -A x -t x1z -v -N 128 "$out" >&2
            exit 1
        fi
        set -e
        mv "$tmpfile" "$out"

        lsdiff \
          ${lib.optionalString (relative != null) "-p1 -i ${lib.escapeShellArg relative}/'*'"} \
          "$out" \
        | sort -u | sed -e 's/[*?]/\\&/g' \
        | xargs -I{} --delimiter='\n' \
          filterdiff \
          --include={} \
          --strip=${toString stripLen} \
          ${
            lib.optionalString (extraPrefix != null) ''
              --addoldprefix=a/${lib.escapeShellArg extraPrefix} \
              --addnewprefix=b/${lib.escapeShellArg extraPrefix} \
            ''
          } \
          --clean "$out" > "$tmpfile"

        if [ ! -s "$tmpfile" ]; then
          echo "error: Normalized patch '$tmpfile' is empty (while the fetched file was not)!" 1>&2
          echo "Did you maybe fetch a HTML representation of a patch instead of a raw patch?" 1>&2
          echo "Fetched file was:" 1>&2
          cat "$out" 1>&2
          exit 1
        fi

        filterdiff \
          -p1 \
          ${toString (map (x: "-x ${lib.escapeShellArg x}") excludes)} \
          ${toString (map (x: "-i ${lib.escapeShellArg x}") includes)} \
          ${
            lib.optionalString (hunks != [ ])
              "-# ${lib.escapeShellArg (lib.concatMapStringsSep "," toString hunks)}"
          } \
          "$tmpfile" > "$out"

        if [ ! -s "$out" ]; then
          echo "error: Filtered patch '$out' is empty (while the original patch file was not)!" 1>&2
          echo "Check your includes and excludes." 1>&2
          echo "Normalized patch file was:" 1>&2
          cat "$tmpfile" 1>&2
          exit 1
        fi
      ''
      + lib.optionalString revert ''
        interdiff "$out" /dev/null > "$tmpfile"
        mv "$tmpfile" "$out"
      ''
      + postFetch;
    }
    // removeAttrs args [
      "relative"
      "stripLen"
      "decode"
      "extraPrefix"
      "excludes"
      "includes"
      "hunks"
      "revert"
      "postFetch"
      "nativeBuildInputs"
    ]
  )

```

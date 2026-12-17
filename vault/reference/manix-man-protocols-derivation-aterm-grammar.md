---
source: cairns/manix-man-protocols-derivation-aterm-grammar.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-grammar

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Grammar --

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

## Grammar

```ebnf
derivation = "Derive(" fields ")"
           | "DrvWithVersion(" version "," fields ")" ;

fields = outputs "," input-drvs "," input-srcs ","
         platform "," builder "," args "," env ;

outputs    = "[" [ output { "," output } ] "]" ;
output     = "(" output-name "," output-path "," hash-algo "," hash ")" ;

input-drvs = "[" [ input-drv { "," input-drv } ] "]" ;
input-drv  = "(" drv-path "," input-drv-node ")" ;

input-srcs = "[" [ store-path { "," store-path } ] "]" ;

builder    = string ;
args       = "[" [ string { "," string } ] "]" ;

env        = "[" [ env-entry { "," env-entry } ] "]" ;
env-entry  = "(" string "," string ")" ;
```

The leaves are all double-quoted, but fall into two kinds.

```ebnf
(* may contain escape sequences *)
string      = '"' { char | escape } '"' ;

(* drawn from restricted alphabets, so never escaped *)
verbatim    = '"' { char } '"' ;

(* Not an alternation but a parameter of the grammar: the store
   directory fixes which one holds, for the whole file at once.
   See the note below. *)
store-path  = ? verbatim under a Unix store directory,
                string under a Windows one ? ;

drv-path    = store-path ; (* a store path whose name ends in ".drv" *)
output-path = store-path | '""' ;
output-name = verbatim ;
platform    = verbatim ;
version     = verbatim ;

hash-algo     = '"' [ method-prefix ] algorithm '"' | '""' ;
method-prefix = "r:" | "text:" | "git:" ;      (* flat has none *)
algorithm     = "blake3" | "md5" | "sha1" | "sha256" | "sha512" ;

hash        = '"' hex-digit { hex-digit } '"' | '""' | '"impure"' ;
```

A `store-path` is a [store path](https://nix.dev/manual/nix/latest/protocols/store-path.html) written in full, store directory included.

Note that the derivation *name* does not appear anywhere.
It is taken from the store path of the derivation, and so must be supplied out-of-band; see below.

> **Note**
>
> `store-path` is the one leaf that is not pinned down by the grammar, and the reason is the store directory.
> A Unix one, `/nix/store`, happens to hold no character the format escapes, so the path can be written verbatim.
> A Windows one does: `C:\ProgramData\nix\store` contains backslashes, which must be escaped, making the leaf a `string`:
>
> ```
> "C:\\ProgramData\\nix\\store/ib3sh3pcz10wsmavxvkdbayhqivbghlq-foo"
> ```
>
> Only the store directory is affected; the `/` separating it from the rest of the path is a forward slash either way.
> Nothing else moves: `output-name`, `platform`, `version` and the two hash fields are drawn from alphabets that never need escaping, whichever store directory is in use.
>
> This is a mode, not a choice made afresh at each store path: one of the two holds throughout a given file, and every store path in it is written that way.
> The mode is not recorded in the file and cannot be recovered from the bytes — a verbatim path is also a well-formed `string` — so it has to be supplied out of band, like the derivation name.
> Nix takes it from the store it is reading or writing for, defaulting to the platform it was built for, and then holds the parser to it: under a Unix store directory a store path carrying an escape is *rejected* rather than accepted as a second spelling of the same path.
> That is what keeps the encoding [canonical](#canonical-form) in either case.

## Related cairns

- [[nix-reference]]

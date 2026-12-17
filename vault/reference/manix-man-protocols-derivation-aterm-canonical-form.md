---
source: cairns/manix-man-protocols-derivation-aterm-canonical-form.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-canonical-form

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Canonical form -- The encoding is meant to be canonical: each derivation has exactly one.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

### Canonical form

The encoding is meant to be canonical: each derivation has exactly one.
This matters because the bytes are hashed, both to content-address the derivation itself and to compute [input-addressed](https://nix.dev/manual/nix/latest/protocols/store-path.html) output paths, so two spellings of the same derivation would be two different derivations.

Accordingly:

- Outputs, input derivations, input sources, and environment variables appear in ascending order of their keys, with no duplicates.
  The same holds of the `output-names` naming which outputs of an input derivation are used.

- A character that can be escaped must be escaped, and no other escape sequence is valid.
  Both halves matter: a literal newline byte inside a string, and `\q`, are each a second way to write something that already has a spelling.

- The fields drawn from restricted alphabets — output names and the platform — contain no escape sequences at all, since an escape there would be a second encoding of the same value rather than a necessary one.
  Store paths are held to the same rule, except where the store directory needs escaping, in which case the escapes are the necessary kind.

- Store paths are written in their canonical form, and the key of an `inputDrvs` entry is a derivation path, ending in `.drv`.

- There is no trailing content after the closing parenthesis.

One exception is known.
The JSON held in the [`__json` environment variable](https://nix.dev/manual/nix/latest/store/derivation/index.html#structured-attrs) of a derivation using structured attributes is *not* required to be canonical JSON.
It must instead be preserved verbatim rather than reserialised.
Since the bytes are hashed, whatever encoding a derivation happens to carry is part of its identity.
Re-emitting it — even as equivalent JSON — would change the derivation.

> **Note**
>
> This is not because canonicity is unwanted here, but because there is no settled notion of it to require.
> "Canonical JSON" has several competing definitions, disagreeing on key ordering, number representation, and Unicode escaping.
> It is also technically fraught:
> for example, without hex literals for floating point, number representation is barely tractable.
> Structured attributes have been in the wild for many years, so any such choice would also have to reckon with the encodings already out there.
> Committing to one of them is therefore not a choice we are yet in a position to make with this format.

## Related cairns

- [[nix-reference]]

---
source: cairns/manix-man-protocols-derivation-aterm-strings.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-protocols-derivation-aterm-strings

> manix 2.37.0pre-5cc4538 manual, protocols/derivation-aterm.md: Strings -- Every leaf above is a double-quoted string.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/protocols/derivation-aterm.md`

### Strings

Every leaf above is a double-quoted string.
Within one, `"` and `\` are escaped with a backslash, and newline, carriage return, and tab are written `\n`, `\r`, and `\t`.
Those five are the only escapes there are, and each of those five characters is only ever written escaped; see [canonical form](#canonical-form).

Fields drawn from restricted alphabets — output names, the platform, and the hash fields — cannot contain any of them, and so are written verbatim.
Store paths are written verbatim too, unless the store directory itself needs escaping; see the note above.

## Related cairns

- [[nix-reference]]

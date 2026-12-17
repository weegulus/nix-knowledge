---
source: cairns/lix-man-language-constructs-context-dependent-keywords.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# lix-man-language-constructs-context-dependent-keywords

> lix 2.96.0 manual, language/constructs.md: Context-dependent keywords -- <dl> <dt id="keywords-__curPos"> <a href="#keywords-__curPos"><code>__curPos</code></a> </dt> <dd> A quasi-constant which will be replaced with an attribute...

source: `/nix/store/rb60p102rqy9wqgp0nl6fmxp59kh7fv6-source/doc/manual/src/language/constructs.md`

## Context-dependent keywords

<dl>
<dt id="keywords-__curPos">
  <a href="#keywords-__curPos"><code>__curPos</code></a>
</dt>
<dd>

A quasi-constant which will be replaced with an attribute set describing
the location where `__curPos` was used, with attributes `file`, `line`,
and `column`. For example, `import ./file.nix` will result in

```nix
{
  column = 1;
  file = "/path/to/some/file.nix";
  line = 1;
}
```

assuming `file.nix` contains nothing but `__curPos`.

In context without a source file (such as `nix-repl`), it will always
be replaced with `null`:

```nix-repl
nix-repl> __curPos
null
```

While it may vaguely look like a builtin, this is a very different beast
that is handled directly by the parser. It thus cannot be shadowed,
bound to a different name, and is also not available under
[`builtins`](https://docs.lix.systems/manual/lix/stable/language/builtin-constants.html#builtins-builtins).

```nix-repl
nix-repl> let __curPos = "no"; in __curPos
null
```

Despite this `__curPos`, much like `or`, may still be used as an identifier,
it is only treated specially when it appears as an unqualified name:

```nix-repl
nix-repl> { __curPos = 1; }.__curPos
1
```

</dd>

<dt id="keywords-or">
  <a href="#keywords-or"><code>or</code></a>
</dt>
<dd>

`or` is used in [Attribute selection](https://docs.lix.systems/manual/lix/stable/language/operators.html#attribute-selection),
where it is a keyword.

However, it is not a keyword in some other contexts, and can be used as
a binding name in attribute sets, let-bindings, non-initial function
application position, and as a label in attribute paths.

Its use as anything other than a keyword is discouraged.

</dd>
</dl>

## Related cairns

- [[nix-reference]]

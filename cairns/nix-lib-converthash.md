+++
name = "nix-lib-converthash"
description = "lib.convertHash -- convertHash lib.convertHash Primop Docs pulled from | This Revision | 16 minutes ago Nix manual Takes 1 arguments args Return the specified representation of a hash string, based on the attributes..."
type = "reference"
tags = ["nix-ref-generated", "nix-ref-lib", "lib-converthash", "builtins-converthash"]
related = ["nix-reference", "nix-builtin-converthash"]
status = "active"
verified = "2026-12-08"
+++

# lib.convertHash

source: https://noogle.dev/f/lib/convertHash/ (fetched 2026-12-08T03:31:31Z, noogle's nixpkgs master, not the pin this reference was generated from)

aliases: `builtins.convertHash`

### convertHash

## lib.convertHash

Primop

Docs pulled from | This Revision | 16 minutes ago

##### Nix manual

Takes 1 arguments

args

Return the specified representation of a hash string, based on the attributes presented in args:

-

`hash`

The hash to be converted. The hash format is detected automatically.

-

`hashAlgo`

The algorithm used to create the hash. Must be one of

- `"md5"`
- `"sha1"`
- `"sha256"`
- `"sha512"`

The attribute may be omitted when `hash` is an SRI hash or when the hash is prefixed with the hash algorithm name followed by a colon. That `<hashAlgo>:<hashBody>` syntax is supported for backwards compatibility with existing tooling.

-

`toHashFormat`

The format of the resulting hash. Must be one of

- `"base16"`
- `"nix32"`
- `"base32"` (deprecated alias for `"nix32"`)
- `"base64"`
- `"sri"`

The result hash is the toHashFormat representation of the hash hash.

Example

Convert a SHA256 hash in Base16 to SRI:

```
builtins.convertHash {
  hash = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
  toHashFormat = "sri";
  hashAlgo = "sha256";
}

```

```
"sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU="

```

Example

Convert a SHA256 hash in SRI to Base16:

```
builtins.convertHash {
  hash = "sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU=";
  toHashFormat = "base16";
}

```

```
"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

```

Example

Convert a hash in the form `<hashAlgo>:<hashBody>` in Base16 to SRI:

```
builtins.convertHash {
  hash = "sha256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
  toHashFormat = "sri";
}

```

```
"sha256-47DEQpj8HBSa+/TImW+5JCeuQeRkm5NMpJWZG3hSuFU="

```

##### Noogle detected

### Aliases

- builtins.convertHash

### Implementation

This function is implemented in c++ and is part of the native nix runtime.

`src/libexpr/primops.cc:4777`

```
static void prim_convertHash(EvalState & state, CallSite callSite, Value * const * args, Value & v)
{
    state.forceAttrs(*args[0], noPos, "while evaluating the first argument passed to builtins.convertHash");
    auto inputAttrs = args[0]->attrs();

    auto iteratorHash = state.getAttr(state.symbols.create("hash"), inputAttrs, "while locating the attribute 'hash'");
    auto hash = state.forceStringNoCtx(*iteratorHash->value, noPos, "while evaluating the attribute 'hash'");

    auto iteratorHashAlgo = inputAttrs->get(state.symbols.create("hashAlgo"));
    std::optional<HashAlgorithm> ha = std::nullopt;
    if (iteratorHashAlgo)
        ha = parseHashAlgo(
            state.forceStringNoCtx(*iteratorHashAlgo->value, noPos, "while evaluating the attribute 'hashAlgo'"));

    auto iteratorToHashFormat = state.getAttr(
        state.symbols.create("toHashFormat"), args[0]->attrs(), "while locating the attribute 'toHashFormat'");
    HashFormat hf = parseHashFormat(
        state.forceStringNoCtx(*iteratorToHashFormat->value, noPos, "while evaluating the attribute 'toHashFormat'"));

    v.mkString(Hash::parseAny(hash, ha).to_string(hf, hf == HashFormat::SRI), state.mem);
}

```

### Implementation

The following is the current implementation of this function.

```
convertHash

```

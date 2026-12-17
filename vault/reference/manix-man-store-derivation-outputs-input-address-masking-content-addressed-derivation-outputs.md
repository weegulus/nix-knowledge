---
source: cairns/manix-man-store-derivation-outputs-input-address-masking-content-addressed-derivation-outputs.md
tags: [nix-ref-generated, nix-ref-manual]
type: reference
status: active
verified: 2026-12-08
---

# manix-man-store-derivation-outputs-input-address-masking-content-addressed-derivation-outputs

> manix 2.37.0pre-5cc4538 manual, store/derivation/outputs/input-address.md: Masking content addressed derivation outputs -- A naive implementation of an output hash computation for input-addressed outputs would be to hash the derivation hash and output together.

source: `/nix/store/9y4gj0j377akqr1w76a3p82z6bz6gqp6-source/doc/manual/source/store/derivation/outputs/input-address.md`

## Masking content addressed derivation outputs {#input-masked-drv}

A naive implementation of an output hash computation for input-addressed outputs would be to hash the derivation hash and output together.
This clearly has the uniqueness properties we want for input-addressed outputs, but suffers from an inefficiency.
Specifically, new builds would be required whenever a change is made to a fixed-output derivation, despite having provably no differences in the inputs to the new derivation compared to what it used to be.
Concretely, this would cause a "mass rebuild" whenever any fetching detail changes, including mirror lists, certificate authority certificates, etc.

To solve this problem, we compute output hashes differently, so that certain output hashes become identical.
We do this by *masking*: before hashing, we rewrite the parts of the derivation whose differences we do not want to see.

There are two maskings, and they are independent:

- *Input masking* replaces each input derivation's store path with a hash standing for what that input *produces*, rather than for the derivation that produces it.
  This is what makes different fixed-output derivation inputs that produce the same outputs stop mattering.

- *Output masking* blanks the derivation's own output paths --- in `outputs`, and in the environment variables named after them.
  This is needed when those very paths are what we are computing; it is not wanted when the derivation is merely being hashed to stand in for an input to something else, where the paths it already has are exactly what identifies it.

A derivation with only the first applied is an *input-masked derivation*; one with both is a *fully masked derivation*.

Every non-injective function induces an equivalence relation on its domain, by saying two elements are equivalent if they map to the same value.
But the equivalence relation induced by input masking is also pleasant to characterize directly, without reference to input masking at all.
Intuitively this makes sense, because the details of how exactly inputs are hashed (which hash function, say) shouldn't matter (ignoring hash collisions and the like) --- all that matters is which derivations are deemed equivalent.
The [semantic properties](#semantic-properties) section below develops this further.

So how do we compute the [hash part](https://nix.dev/manual/nix/latest/store/store-path.html#digest) of the output paths of an input-addressed derivation?
This is done by the function `hashInputMaskedDerivation`, shown below, which does the input masking itself; its callers do any output masking.

First, a word on inputs.
`hashInputMaskedDerivation` is only defined on derivations whose [inputs](https://nix.dev/manual/nix/latest/store/derivation/index.html#inputs) take the first-order form:
```typescript
type ConstantPath = {
  path: StorePath;
};

type FirstOrderOutputPath = {
  drvPath: StorePath;
  output: OutputName;
};

type FirstOrderDerivingPath = ConstantPath | FirstOrderOutputPath;

type Inputs = Set<FirstOrderDerivingPath>;
```

For the algorithm below, we adopt a derivation where the two types of (first order) derived paths are partitioned into two sets, as follows:
```typescript
type Derivation = {
  // inputs: Set<FirstOrderDerivingPath>; // replaced
  inputSrcs: Set<ConstantPath>; // new instead
  inputDrvOutputs: Set<FirstOrderOutputPath>; // new instead
  // ...other fields...
};
```

In the [currently-experimental][xp-feature-dynamic-derivations] higher-order case where outputs of outputs are allowed as [deriving paths][deriving-path] and thus derivation inputs, derivations using that generalization are not valid arguments to this function.
Those derivations must be (partially) [resolved](https://nix.dev/manual/nix/latest/store/resolution.html) enough first, to the point where no such higher-order inputs remain.
Then, and only then, can input addresses be assigned.

```
function hashInputMaskedDerivation(drv) -> Hash:
    assert(drv.outputs are input-addressed)
    drv′ ← drv with {
        inputDrvOutputs = ⋃(
            assert(drvPath is store path)
            case hashOutputsOrInputMaskedDerivation(readDrv(drvPath)) of
                drvHash : Hash →
                    (drvHash.toBase16(), output)
                outputHashes : Map[String, Hash] →
                    (outputHashes[output].toBase16(), "out")
            | (drvPath, output) ∈ drv.inputDrvOutputs
        )
    }
    return hashSHA256(printDrv(drv′))

function hashOutputsOrInputMaskedDerivation(drv) -> Map[String, Hash] | Hash:
    if drv.outputs are content-addressed:
        return {
            outputName ↦ hashSHA256(
                "fixed:out:" + ca.printMethodAlgo() +
                ":" + ca.hash.toBase16() +
                ":" + ca.makeFixedOutputPath(drv.name, outputName))
            | (outputName ↦ output) ∈ drv.outputs
            , ca = output.contentAddress // or get from build trace if floating
        }
    else: // drv.outputs are input-addressed
        return hashInputMaskedDerivation(drv)
```

## Related cairns

- [[nix-reference]]

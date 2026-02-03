# zattiriSort

`zattiriSort` is a deliberately impractical sorting algorithm created as a theoretical exercise in algorithm analysis.

## Description

The algorithm deterministically enumerates all possible sequences of element swaps, up to a maximum of `n − 1` swaps, and terminates as soon as a sorted permutation is found. The recursion depth is strictly bounded, guaranteeing termination in finite time.

## Intent

The primary goal of `zattiriSort` is to demonstrate that:

* a sorting algorithm can be **fully deterministic**,
* **guaranteed to terminate**,
* and yet have a time complexity **worse than bogosort**.

## Time Complexity

The time complexity of `zattiriSort` is derived as:
```math
\Theta(n^{2n-1})
```
See [`complexity.md`](docs/complexity.md) for full derivation.
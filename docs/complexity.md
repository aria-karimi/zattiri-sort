# Time Complexity Analysis of `zattiriSort`

This document formally derives the time complexity of the algorithm `zattiriSort` in the **best case**, **worst case**, and **average case**. The analysis corrects and refines earlier arguments to ensure full mathematical rigor while preserving the original notation and tone.

---

## 1. Problem Description

The algorithm operates as follows:

* Given an array of length `n`.
* It attempts to sort the array by **recursively enumerating swap sequences**.
* A maximum of `n − 1` swaps is allowed.
* At every recursive call, the algorithm:

  * Checks whether the array is sorted.
  * If not sorted and swaps remain, it enumerates **all index pairs `(i, j)` with `i < j`**, applies the swap, and recurses.

The key recursive function is:

```
trySwaps(array, depth)
```

where:

* `depth = n − 1`
* `n = len(array)`

---

## 2. Basic Quantities

### 2.1 Number of Enumerated Swaps per Call

For an array of length `n`, the number of distinct index pairs `(i, j)` with `i < j` is:

```math
M = \binom{n}{2} = \frac{n(n - 1)}{2}
```

At each recursive call, the algorithm **enumerates** all such pairs and may generate up to `M` recursive calls.

---

### 2.2 Cost of a Single Call

In one invocation of `trySwaps`:

* The function `isSorted(array)` is executed once.
* `isSorted` performs `n − 1` adjacent comparisons.

Thus, the non-recursive cost of a single call is:

```math
\Theta(n)
```

---

## 3. Recurrence Definition

Let:

* `T(d)` denote the running time of `trySwaps` when `d` swaps remain.

### 3.1 Base Cases

1. **Array is already sorted**:

```math
T_{\text{sorted}}(n) = \Theta(n)
```

2. **No swaps left (`d = 0`)**:

```math
T(0) = \Theta(n)
```

In both cases, only the `isSorted` check is performed.

---

### 3.2 Recursive Case

If the array is not sorted and `d > 0`:

* One `isSorted` check is performed: $\Theta(n)$
* All `M` index pairs are enumerated, each producing a recursive call with depth `d − 1`

Therefore, the recurrence relation is:

```math
T(d) = M T(d - 1) + \Theta(n)
```

---

## 4. Worst-Case Time Complexity

### 4.1 Worst-Case Assumptions

* The array is not sorted at any recursive level until depth `0`.
* No recursive branch terminates early.
* All enumerated recursive calls are executed.

---

### 4.2 Expansion of the Recurrence

Let the recurrence be written as:

```math
T(d) = M T(d - 1) + c n
```

for some constant `c > 0`.

Repeated expansion yields:

```math
T(d) = M^k T(d - k) + c n \sum_{i=0}^{k-1} M^i
```

---

### 4.3 Substitution of the Base Case

The recursion terminates when:

```math
d - k = 0 \Rightarrow k = d
```

Substituting `k = d` gives:

```math
T(d) = M^d T(0) + c n \sum_{i=0}^{d-1} M^i
```

Using $T(0) = \Theta(n)$ and the closed form of the geometric series:

```math
\sum_{i=0}^{d-1} M^i = \frac{M^d - 1}{M - 1} = \Theta(M^d)
```

we obtain:

```math
T(d) = \Theta(n M^d)
```

---

### 4.4 Substitution of `d = n − 1`

```math
T_{\text{worst}}(n) = \Theta\!\left(n \left(\frac{n(n - 1)}{2}\right)^{n - 1}\right)
```

Since:

```math
\frac{n(n - 1)}{2} = \Theta(n^2)
```

this simplifies to:

```math
T_{\text{worst}}(n) = \Theta(n^{2n - 1})
```

---

## 5. Best-Case Time Complexity

### 5.1 Best-Case Assumption

* The input array is already sorted.
* The algorithm terminates after the first `isSorted` check.

---

### 5.2 Best-Case Complexity

Only a single pass of `isSorted` is executed:

```math
T_{\text{best}}(n) = \Theta(n)
```

---

## 6. Average-Case Time Complexity

### 6.1 Average-Case Model

* The input array is a uniformly random permutation of length `n`.
* The algorithm explores swap sequences in a fixed, deterministic order.
* No heuristic or pruning is applied beyond early termination upon finding a sorted permutation.

---

### 6.2 Expected Behavior of Early Termination

At any recursive call, the probability that the current permutation is already sorted is:

```math
\frac{1}{n!}
```

For all $n \ge 2$, this probability is negligible. Consequently, the expected number of recursive calls explored before encountering a sorted permutation grows superpolynomially with `n`.

Moreover, the algorithm does not preferentially explore swap sequences that reduce disorder. As a result, early termination does not asymptotically reduce the expected number of explored recursive calls compared to the full recursion tree.

Therefore, the expected number of executed recursive calls is asymptotically proportional to the number of nodes in the complete recursion tree of depth `n − 1`.

---

### 6.3 Average-Case Recurrence and Solution

Under this expectation, the average-case recurrence matches the worst-case recurrence:

```math
T(d) = M T(d - 1) + \Theta(n)
```

with:

```math
d = n − 1
```

Solving as before yields:

```math
T_{\text{avg}}(n) = \Theta\!\left(n \left(\frac{n(n - 1)}{2}\right)^{n - 1}\right)
           = \Theta(n^{2n - 1})
```

---

## 7. Final Summary

Best case:

```math
\Theta(n)
```

Worst case:

```math
\Theta(n^{2n - 1})
```

Average case:

```math
\Theta(n^{2n - 1})
```
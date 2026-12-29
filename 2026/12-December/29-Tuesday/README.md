# LeetCode 3530: Maximum Profit from Valid Topological Order in DAG

## Problem Summary

Given a Directed Acyclic Graph (DAG) with `n` nodes ($n \le 22$), a list of directed `edges` representing dependencies (`u -> v` means `u` must come before `v`), and a `score` array for each node, find the **maximum possible profit** from a valid topological ordering.

If a node `i` is placed at the 1-based position `pos` in the topological order, it contributes:

$$
\text{score}[i] \times \text{pos}
$$

---

## Approach: Bitmask Dynamic Programming

Because $n \le 22$, we can represent any subset of already-placed nodes as an $n$-bit integer (`mask`).

1. **Fast Path (No Edges):** If there are no dependency constraints, the optimal strategy is simply to place nodes with smaller scores earlier and larger scores later. Sorting `score` in ascending order and computing $\sum_{i=0}^{n-1} \text{score}[i] \times (i + 1)$ solves this in $O(n \log n)$ time.

2. **Prerequisite Bitmask:** For every node `v`, build a bitmask `need[v]` where bit `u` is set if there is a directed edge `u -> v`.

3. **DP State & Transition:**

   * Let `dp[mask]` be the maximum profit achievable after placing the subset of nodes indicated by `mask`.
   * Initialize `dp = [-1] * (1 << n)` and `dp[0] = 0`.
   * For each reachable `mask` (`dp[mask] != -1`):
     * The next node placed will be at 1-based position `pos = mask.bit_count() + 1`.
     * For each node `i` not yet in `mask`, check if all its prerequisites are satisfied:

       ```python
       (mask & need[i]) == need[i]
       ```
     * Transition to `new_mask = mask | (1 << i)`:

       $$
       \text{dp}[\text{new\_mask}] = \max(\text{dp}[\text{new\_mask}], \text{dp}[\text{mask}] + \text{score}[i] \times \text{pos})
       $$

4. **Result:** The answer is `dp[(1 << n) - 1]` (or `dp[-1]`), representing the state where all `n` nodes have been placed.

---

## Python Solution

```python
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Fast path when there are no dependency constraints
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))

        # need[v] stores a bitmask of all prerequisites u for edge u -> v
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = mask.bit_count() + 1
            for i in range(n):
                bit = 1 << i
                # Node i is not yet placed, and all its prerequisites are placed
                if not (mask & bit) and (mask & need[i]) == need[i]:
                    new_mask = mask | bit
                    val = cur + score[i] * pos
                    if val > dp[new_mask]:
                        dp[new_mask] = val

        return dp[-1]
```

---

## Complexity Analysis

* **Time Complexity:** $O(n \cdot 2^n)$\
  In the worst case, we iterate through all $2^n$ bitmasks and check up to $n$ nodes per mask. Using an explicit `if val > dp[new_mask]` comparison avoids the overhead of `max()`, keeping constant factors low in Python.
* **Space Complexity:** $O(2^n)$\
  Used to store the `dp` array of size $2^n$.

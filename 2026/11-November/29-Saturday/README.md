

# 2076. Process Restricted Friend Requests

## Problem Description
Process friend requests one by one. A request between two people is accepted only if merging their friendship groups does not violate any given restriction.

A restriction `[x, y]` means that person `x` and person `y` must never belong to the same friendship group.

For each request, return `True` if it is accepted and `False` otherwise.

## Approach: Disjoint Set Union (DSU)

We use the Disjoint Set Union (Union-Find) data structure to keep track of friendship groups.

- **Initialize:** Each person starts in their own group.
- **Find:** Find the root parent of each person using path compression.
- **Check Requests:** For each request `(u, v)`, find their group representatives.
- **Validate Restrictions:** Check whether merging these two groups would violate any restriction.
- **Merge:** If no restriction is violated, merge the groups and accept the request. Otherwise, reject it.

## Python Solution

```python
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:
                ans.append(True)
                continue

            valid = True

            for a, b in restrictions:
                ra, rb = find(a), find(b)

                if (ra == ru and rb == rv) or (ra == rv and rb == ru):
                    valid = False
                    break

            if valid:
                parent[ru] = rv
                ans.append(True)
            else:
                ans.append(False)

        return ans
```

## Complexity Analysis

- **Time Complexity:** O(q × r × α(n)), where q is the number of requests, r is the number of restrictions, and α(n) is the inverse Ackermann function.
- **Space Complexity:** O(n), for storing the DSU parent array.

## Key Concepts
- Disjoint Set Union (DSU)
- Union-Find
- Path Compression
- Graph Connectivity
- Constraint Checking

```



# 2097. Valid Arrangement of Pairs

## Problem
You are given a 2D integer array `pairs` where `pairs[i] = [start_i, end_i]`.

An arrangement of pairs is valid if for every index `i` (except the last one), the end of pair `i` is equal to the start of pair `i + 1`.

Return any valid arrangement of `pairs`.

## Approach: Hierholzer's Algorithm (Eulerian Path)

Treat each pair `[u, v]` as a directed edge from node `u` to node `v`.

The objective is to find an Eulerian path that uses every directed edge exactly once.

### Algorithm

1. Build a directed graph using an adjacency list.
2. Calculate the in-degree and out-degree of every node.
3. Find the starting node:
   - If a node has `outdegree - indegree = 1`, use it as the starting node.
   - Otherwise, use the starting node of the first pair.
4. Use a stack to perform Hierholzer's algorithm.
5. Reverse the generated path.
6. Convert consecutive nodes into pairs and return the result.

## Python Solution

```python
from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [
            [path[i], path[i + 1]]
            for i in range(len(path) - 1)
        ]
```

## Complexity Analysis

- **Time Complexity:** O(E), where E is the number of pairs. Each edge is processed exactly once.
- **Space Complexity:** O(V + E), where V is the number of distinct vertices and E is the number of edges.

## Key Concepts

- Directed Graph
- In-degree and Out-degree
- Eulerian Path
- Hierholzer's Algorithm
- Stack
- Graph Traversal

## Example

**Input:**
```text
pairs = [[5,1],[4,5],[11,9],[9,4]]
```

**Output:**
```text
[[11,9],[9,4],[4,5],[5,1]]
```

**Explanation:**

- 11 → 9
- 9 → 4
- 4 → 5
- 5 → 1

Every pair is used exactly once, and the end of each pair matches the start of the next pair.

## Tags

`Array` `Graph` `Eulerian Path` `Depth-First Search`

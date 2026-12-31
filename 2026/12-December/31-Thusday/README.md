# 1791. Find Center of Star Graph

## Problem Statement
There is an undirected **star graph** consisting of `n` nodes labeled from `1` to `n`. A star graph is a graph where there is one **center** node and **exactly** `n - 1` edges that connect the center node with every other node.

You are given a 2D integer array `edges` where each `edges[i] = [u_i, v_i]` indicates that there is an edge between the nodes `u_i` and `v_i`. Return the center of the given star graph.

## Approach
In a valid star graph, the center node is connected to every other node, meaning it appears in **every edge**. Therefore, we only need to compare the first two edges (`edges[0]` and `edges[1]`). The common node between them is the center.

## Solution (Python)

```python
from typing import List


class Solution:

    def findCenter(self, edges: List[List[int]]) -> int:
        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]

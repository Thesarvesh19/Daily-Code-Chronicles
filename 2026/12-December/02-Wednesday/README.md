# LeetCode 1202 – Smallest String With Swaps

## Problem
You are given a string s and an array of pairs. Each pair [a, b] represents two indices that can be swapped.

You can swap characters at these indices any number of times. Return the lexicographically smallest string that can be obtained.

## Approach: Disjoint Set Union (DSU)

Use the Union-Find data structure to identify connected components of indices.

### Algorithm
1. Initialize parent and rank arrays.
2. Process every pair using the union() function.
3. Group characters belonging to the same connected component.
4. Sort each group's characters in descending order.
5. Traverse the original string and pick the smallest available character from the corresponding group.
6. Return the resulting string.

## Python Solution

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        parent = list(range(len(s)))
        rank = [0] * len(s)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if rank[root_x] < rank[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x

            if rank[root_x] == rank[root_y]:
                rank[root_x] += 1

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(len(s)):
            root = find(i)
            if root not in groups:
                groups[root] = []
            groups[root].append(s[i])

        for group in groups.values():
            group.sort(reverse=True)

        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return ''.join(result)

## Complexity Analysis

Time Complexity: O(N log N + P × α(N))
Space Complexity: O(N)

Where:
N = Length of the string
P = Number of swap pairs
α(N) = Inverse Ackermann function

## Example

Input:
s = "dcab"
pairs = [[0, 3], [1, 2]]

Output:
"bacd"

Explanation:
- Indices 0 and 3 form one connected component.
- Indices 1 and 2 form another connected component.
- Sort the characters within each component.
- Place the smallest available character at each corresponding index.
- The lexicographically smallest string is "bacd".

## Key Concepts
- Disjoint Set Union (DSU)
- Union by Rank
- Path Compression
- Connected Components
- Sorting

## Conclusion
The solution uses Disjoint Set Union to efficiently identify groups of swappable indices. Sorting the characters within each connected component helps construct the lexicographically smallest possible string.

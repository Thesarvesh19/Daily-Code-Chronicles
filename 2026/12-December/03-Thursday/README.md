
# 1203. Sort Items by Groups Respecting Dependencies

## Problem
There are `n` items grouped into `m` groups. Each item belongs to exactly one group or no group initially.

You are given a list of dependencies where `beforeItems[i]` contains items that must appear before item `i`.

Return a valid ordering of all items such that:
- Items belonging to the same group are placed consecutively.
- All dependency requirements are satisfied.

If no valid ordering exists, return an empty list.

## Approach: Topological Sorting (Kahn's Algorithm)

The problem is solved using two separate topological sorts:

1. **Assign Unique Groups**
   - Assign a new unique group to every item whose group is `-1`.
   - This ensures every item belongs to exactly one group.

2. **Build Two Directed Graphs**
   - Item Graph: Represents dependencies between individual items.
   - Group Graph: Represents dependencies between different groups.

3. **Calculate Indegrees**
   - Maintain indegree arrays for both graphs.
   - Indegree represents the number of incoming dependencies.

4. **Perform Topological Sorting**
   - Apply Kahn's Algorithm to sort individual items.
   - Apply Kahn's Algorithm to sort groups.
   - If either sorting fails, return an empty list because a cycle exists.

5. **Construct the Final Answer**
   - Collect sorted items according to their groups.
   - Append each group's items in the topological order of groups.

## Python Solution

```python
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topological_sort(graph, indegree, size):
            queue = deque(
                i for i in range(size) if indegree[i] == 0
            )
            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == size else []

        sorted_items = topological_sort(item_graph, item_indegree, n)

        if not sorted_items:
            return []

        sorted_groups = topological_sort(group_graph, group_indegree, m)

        if not sorted_groups:
            return []

        grouped_items = defaultdict(list)

        for item in sorted_items:
            grouped_items[group[item]].append(item)

        answer = []

        for g in sorted_groups:
            answer.extend(grouped_items[g])

        return answer
```

## Complexity Analysis

- **Time Complexity:** O(n + m + E), where E is the total number of dependency edges.
- **Space Complexity:** O(n + m + E) for graphs, indegree arrays, queues, and result storage.

## Key Concepts
- Graph Theory
- Topological Sorting
- Kahn's Algorithm (BFS)
- Directed Acyclic Graph (DAG)
- Indegree Calculation
- Group-Based Dependency Management

## Topics
`Array` `Graph` `Topological Sort` `Breadth-First Search` `Hash Table`

## Difficulty
Hard

## Platform
LeetCode

## Problem Number
1203
```


from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create item-level and group-level graphs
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

        # Topological sort helper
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

        # Sort items according to dependencies
        sorted_items = topological_sort(item_graph, item_indegree, n)

        if not sorted_items:
            return []

        # Sort groups according to dependencies
        sorted_groups = topological_sort(group_graph, group_indegree, m)

        if not sorted_groups:
            return []

        # Collect sorted items by group
        grouped_items = defaultdict(list)

        for item in sorted_items:
            grouped_items[group[item]].append(item)

        # Build final answer in group order
        answer = []

        for g in sorted_groups:
            answer.extend(grouped_items[g])

        return answer

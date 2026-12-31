from typing import List


class Solution:

    def findCenter(self, edges: List[List[int]]) -> int:
        # The center node must appear in both the first and second edge
        if edges[0][0] in edges[1]:
            return edges[0][0]
        return edges[0][1]

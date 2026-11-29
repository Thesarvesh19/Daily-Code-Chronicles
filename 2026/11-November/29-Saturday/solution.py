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

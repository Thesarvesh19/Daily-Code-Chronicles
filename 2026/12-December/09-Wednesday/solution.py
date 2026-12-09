
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)

        if m > n:
            return False

        # Build character conversion graph
        reachable = [[False] * 26 for _ in range(26)]

        for i in range(26):
            reachable[i][i] = True

        for a, b in mappings:
            reachable[ord(a) - ord('a')][ord(b) - ord('a')] = True

        # Floyd-Warshall: find all reachable conversions
        for k in range(26):
            for i in range(26):
                for j in range(26):
                    if reachable[i][k] and reachable[k][j]:
                        reachable[i][j] = True

        # Check every possible substring
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                x = ord(s[i + j]) - ord('a')
                y = ord(sub[j]) - ord('a')

                if not reachable[x][y]:
                    match = False
                    break

            if match:
                return True

        return False

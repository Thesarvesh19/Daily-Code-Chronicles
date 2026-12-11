
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)

        if m > len(t):
            return False

        without = 0
        with_replace = -1

        for ch in t:
            old_without = without
            old_with = with_replace

            # Continue matching after using the replacement
            if old_with >= 0 and old_with < m:
                if s[old_with] == ch:
                    with_replace = old_with + 1

            # Use the one allowed replacement
            if old_without < m:
                with_replace = max(
                    with_replace, old_without + 1
                )

            # Match without using a replacement
            if old_without < m and s[old_without] == ch:
                without = old_without + 1

            if without == m or with_replace == m:
                return True

        return False

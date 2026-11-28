from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        max_factor = n

        freq = [0] * (max_factor + 1)
        min_price = float('inf')

        for f, p in items:
            freq[f] += 1
            min_price = min(min_price, p)

        multiples = [0] * (max_factor + 1)

        for f in range(1, max_factor + 1):
            for j in range(f, max_factor + 1, f):
                multiples[f] += freq[j]

        items.sort(key=lambda x: x[1])

        ans = 0

        for f, p in items:
            if p > 2 * min_price:
                break

            free_count = multiples[f] - 1

            if free_count <= 0:
                continue

            take = min(free_count, budget // p)
            budget -= take * p
            ans += 2 * take

        ans += budget // min_price

        return ans

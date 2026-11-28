# LeetCode 3947 – Maximum Number of Items From Sale II

## Problem Description
The goal is to maximize the number of items purchased within a given budget, taking advantage of the problem's item-reward rules.

## Approach
- Count the frequency of each factor.
- Calculate how many factors are divisible by each factor using multiples counting.
- Sort the items by price in ascending order.
- Greedily purchase eligible items while staying within the budget.
- Use the remaining budget to purchase the cheapest item.

## Python Solution
```python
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

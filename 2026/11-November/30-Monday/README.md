# 1357. Apply Discount Every n Orders

## Problem
Design a cashier system that applies a discount to every `n`th customer. The cashier maintains product prices and calculates the total bill for each customer. If the customer is the `n`th customer, the specified discount is applied to their bill.

## Approach
- Store product IDs and their prices in a dictionary for fast lookup.
- Maintain a counter to track the number of customers served.
- Calculate the total bill using the product IDs and quantities.
- If the customer count is divisible by `n`, apply the discount to the total bill.

## Python Solution
```python
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = sum(self.price_map[p] * a for p, a in zip(product, amount))

        if self.count % self.n == 0:
            total *= (100 - self.discount) / 100

        return total

# LeetCode 1201 – Ugly Number III

## Problem Statement
Given three integers `n`, `a`, `b`, and `c`, return the `n`th ugly number.

An ugly number is a positive integer divisible by `a`, `b`, or `c`.

## Approach: Binary Search + Inclusion-Exclusion Principle

1. **Binary Search:** Search for the smallest number in the range `[1, 2 * 10^9]` that contains at least `n` ugly numbers.
2. **Counting:** For a given `mid`, count the numbers divisible by `a`, `b`, or `c`.
3. **Inclusion-Exclusion:**
   - Add multiples of `a`, `b`, and `c`.
   - Subtract multiples of `LCM(a, b)`, `LCM(a, c)`, and `LCM(b, c)` to avoid double counting.
   - Add multiples of `LCM(a, b, c)` back.
4. **Update Search:** If the count is at least `n`, move the right boundary to `mid`. Otherwise, move the left boundary to `mid + 1`.
5. Return `left` when the binary search ends.

## C++ Solution

class Solution {
public:
    long long nthUglyNumber(int n, int a, int b, int c) {
        long long A = a, B = b, C = c;

        long long ab = lcm(A, B);
        long long ac = lcm(A, C);
        long long bc = lcm(B, C);
        long long abc = lcm(ab, C);

        long long left = 1, right = 2000000000LL;

        while (left < right) {
            long long mid = left + (right - left) / 2;

            long long count = mid / A + mid / B + mid / C
                            - mid / ab - mid / ac - mid / bc
                            + mid / abc;

            if (count >= n)
                right = mid;
            else
                left = mid + 1;
        }

        return left;
    }

private:
    long long lcm(long long x, long long y) {
        return x / gcd(x, y) * y;
    }

    long long gcd(long long x, long long y) {
        return y == 0 ? x : gcd(y, x % y);
    }
};

## Complexity Analysis

- **Time Complexity:** O(log(2 * 10^9)) – Binary search takes approximately 31 iterations.
- **Space Complexity:** O(1) – Only a few variables are used.

## Key Concepts

- Binary Search
- Number Theory
- GCD (Greatest Common Divisor)
- LCM (Least Common Multiple)
- Inclusion-Exclusion Principle

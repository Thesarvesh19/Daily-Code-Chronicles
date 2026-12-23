# LeetCode 2262 - Total Appeal of a String

- **Problem:** Sum the appeal (number of distinct characters) of every substring of `s`.
- **Time Complexity:** $O(n)$
- **Space Complexity:** $O(1)$

## Approach

### Contribution Technique
Instead of iterating over all $\frac{n(n+1)}{2}$ substrings, count how many substrings treat `s[i]` as the **first occurrence** of its character `c`:

- Valid left endpoints `l`: `last_seen[c] < l <= i` -> `i - last_seen[c]` choices
- Valid right endpoints `r`: `i <= r < n` -> `n - i` choices
- Contribution of index `i`: `(i - last_seen[c]) * (n - i)`

Use `long long` to avoid overflow (for $n = 10^5$, the result can reach $\approx 10^{11}$).

### Equivalent DP Formulation
Track `curr`, the sum of appeals of all substrings ending at `i`:
- `curr += i - last_seen[c]`
- `total += curr`
- `last_seen[c] = i`

## C++ Solution

```cpp
class Solution {
public:
    long long appealSum(string s) {
        int n = static_cast<int>(s.size());
        vector<int> last_seen(26, -1);
        long long total = 0;

        for (int i = 0; i < n; ++i) {
            int c = s[i] - 'a';
            long long left_choices = i - last_seen[c];
            long long right_choices = n - i;
            total += left_choices * right_choices;
            last_seen[c] = i;
        }

        return total;
    }
};

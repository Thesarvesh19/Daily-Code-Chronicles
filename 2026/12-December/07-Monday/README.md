**
# 2086. Minimum Number of Food Buckets to Feed the Hamsters

## Problem
You are given a 0-indexed string `hamsters` of length `n`, consisting of characters:
- `'H'` represents a hamster.
- `'.'` represents an empty space.

Each hamster needs to have a food bucket placed immediately to its left or right.

Return the minimum number of food buckets needed to feed all hamsters. If it is impossible to feed all hamsters, return `-1`.

## Approach: Greedy

We use a Greedy Algorithm to minimize the number of buckets.

### Algorithm
1. Convert the input string into a character array.
2. Traverse the array from left to right.
3. If the current character is `'H'`:
   - If there is already a bucket `'B'` on its left, skip it.
   - Otherwise, try placing a bucket on its right if the position is empty.
   - If the right position is unavailable, try placing a bucket on its left.
   - If neither position is available, return `-1`.
4. Return the total number of buckets placed.

Placing a bucket on the right first is optimal because it may also feed the next hamster.

## Java Solution

```java
class Solution {
    public int minimumBuckets(String hamsters) {
        char[] arr = hamsters.toCharArray();
        int n = arr.length;
        int buckets = 0;

        for (int i = 0; i < n; i++) {
            if (arr[i] == 'H') {

                // Already fed by a bucket on the left
                if (i > 0 && arr[i - 1] == 'B') {
                    continue;
                }

                // Place bucket on the right if possible
                if (i + 1 < n && arr[i + 1] == '.') {
                    arr[i + 1] = 'B';
                    buckets++;
                }

                // Otherwise, place bucket on the left
                else if (i > 0 && arr[i - 1] == '.') {
                    arr[i - 1] = 'B';
                    buckets++;
                }

                // No valid position available
                else {
                    return -1;
                }
            }
        }

        return buckets;
    }
}
```

## Example

**Input:**
```text
hamsters = "H..H"
```

**Output:**
```text
2
```

**Explanation:**

We place one bucket next to each hamster.

```text
H B . H B
```

Both hamsters receive food using 2 buckets.

## Complexity Analysis

- **Time Complexity:** O(n) — We traverse the character array only once.
- **Space Complexity:** O(n) — We convert the input string into a character array.

## Key Concepts
- Greedy Algorithm
- String Manipulation
- Array Traversal
- Conditional Logic

## Language
Java
**

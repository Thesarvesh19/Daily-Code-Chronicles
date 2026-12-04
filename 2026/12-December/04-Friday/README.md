
# LeetCode 3884 – First Matching Character From Both Ends

## Problem Description
Given a string `s`, find the smallest index `i` such that the character at index `i` is equal to the character at index `n - i - 1`, where `n` is the length of the string.

Return the smallest matching index. If no matching index exists, return `-1`.

## Approach: Two Pointers

1. Calculate the length of the string.
2. Iterate from the beginning up to the middle of the string.
3. Compare `s[i]` with `s[n - i - 1]`.
4. If both characters match, return `i`.
5. If no matching characters are found, return `-1`.

## Python Solution

class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n // 2 + 1):
            if s[i] == s[n - i - 1]:
                return i

        return -1

## Java Solution

class Solution {
    public int firstMatchingIndex(String s) {
        int n = s.length();

        for (int i = 0; i <= n / 2; i++) {
            if (s.charAt(i) == s.charAt(n - i - 1)) {
                return i;
            }
        }

        return -1;
    }
}

## C++ Solution

class Solution {
public:
    int firstMatchingIndex(string s) {
        int n = s.length();

        for (int i = 0; i <= n / 2; i++) {
            if (s[i] == s[n - i - 1]) {
                return i;
            }
        }

        return -1;
    }
};

## Complexity Analysis

- Time Complexity: O(n) – At most half of the string is traversed.
- Space Complexity: O(1) – Only constant extra space is used.

## Key Concepts

- String Manipulation
- Two Pointers
- Character Comparison
- Indexing

## Example

Input:
s = "abcacbd"

Output:
1

Explanation:
- Index 0: 'a' != 'd'
- Index 1: 'b' == 'b'

Therefore, the smallest matching index is 1.

---

Problem Number: 3884
Difficulty: Easy
Topic: Strings, Two Pointers
Languages: Python, Java, C++


# 1844. Replace All Digits with Characters

## Problem Description

You are given a 0-indexed string `s` containing an even number of characters.

For every odd-indexed character in the string, replace it with the character obtained by shifting the previous character by the digit at the current index.

More formally:
- If `s[i]` is a digit, replace it with the character `s[i - 1] + shift`.
- The shift value is the integer represented by `s[i]`.
- Even-indexed characters remain unchanged.

Return the modified string.

## Example 1

**Input:**
```text
s = "a1c1e1"
```

**Output:**
```text
"abcedf"
```

**Explanation:**

- `a + 1 = b`
- `c + 1 = d`
- `e + 1 = f`

Therefore, the resulting string is `"abcedf"`.

## Example 2

**Input:**
```text
s = "a1b2c3d4e"
```

**Output:**
```text
"abbdcfdhe"
```

**Explanation:**

- `a + 1 = b`
- `b + 2 = d`
- `c + 3 = f`
- `d + 4 = h`

The final character remains unchanged.

## Approach: String Traversal

1. Traverse the string from index `1`.
2. Move through the string using a step of `2` because digits appear at odd indices.
3. Convert the current digit into an integer by subtracting `'0'`.
4. Add the shift value to the previous character.
5. Replace the current digit with the resulting character.
6. Return the modified string.

## C++ Solution

```cpp
class Solution {
public:
    string replaceDigits(string s) {
        for (int i = 1; i < s.length(); i += 2) {
            int shift = s[i] - '0';
            s[i] = s[i - 1] + shift;
        }

        return s;
    }
};
```

## Java Solution

```java
class Solution {
    public String replaceDigits(String s) {
        char[] arr = s.toCharArray();

        for (int i = 1; i < arr.length; i += 2) {
            int shift = arr[i] - '0';
            arr[i] = (char) (arr[i - 1] + shift);
        }

        return new String(arr);
    }
}
```

## Python Solution

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = list(s)

        for i in range(1, len(arr), 2):
            shift = int(arr[i])
            arr[i] = chr(ord(arr[i - 1]) + shift)

        return "".join(arr)
```

## Complexity Analysis

Let `n` be the length of the input string.

- **Time Complexity:** O(n) – We traverse the string once, processing every alternate character.
- **Space Complexity:**
  - C++: O(1) auxiliary space, as the input string is modified directly.
  - Java: O(n) for the character array.
  - Python: O(n) for the character list and resulting string.

## Key Concepts Used

- String Manipulation
- Character Arithmetic
- ASCII Values
- Iteration
- Type Conversion

## Key Takeaway

Characters can be shifted using their ASCII values.

For example:

```text
'a' + 1 = 'b'
'b' + 2 = 'd'
'c' + 3 = 'f'
```

Using character arithmetic makes the solution simple and efficient.

## Submission Details

- **Platform:** LeetCode
- **Problem Number:** 1844
- **Problem Name:** Replace All Digits with Characters
- **Difficulty:** Easy
- **Languages:** C++, Java, Python
- **Time Complexity:** O(n)

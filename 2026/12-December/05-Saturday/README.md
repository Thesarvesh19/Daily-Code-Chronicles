# 3561. Resulting String After Adjacent Removals

## Problem Description
Given a string `s`, repeatedly remove adjacent characters that are consecutive letters in the English alphabet, including the circular pair `'a'` and `'z'`.

Return the resulting string after all possible removals.

## Approach: Stack

We use a stack to process the string efficiently.

### Algorithm
1. Initialize an empty stack.
2. Traverse the string character by character.
3. Check whether the stack is empty.
4. If it is not empty, calculate the ASCII difference between the current character and the top character.
5. If the difference is `1` or `25`, remove the top character.
6. Otherwise, push the current character onto the stack.
7. Return the remaining stack as the resulting string.

## C++ Solution

\`\`\`cpp
class Solution {
public:
    string resultingString(string s) {
        string st;

        for (char c : s) {
            if (!st.empty() &&
                (abs(c - st.back()) == 1 ||
                 abs(c - st.back()) == 25)) {
                st.pop_back();
            } else {
                st.push_back(c);
            }
        }

        return st;
    }
};
\`\`\`

## Complexity Analysis

- **Time Complexity:** O(n) — Each character is pushed and popped at most once.
- **Space Complexity:** O(n) — The stack can store up to n characters.

## Key Concepts
- Stack
- String Manipulation
- ASCII Values
- Greedy Approach

## Example

**Input:**
\`\`\`text
s = "adcb"
\`\`\`

**Output:**
\`\`\`text
""
\`\`\`

## Key Takeaway
Using a stack allows us to remove adjacent consecutive characters efficiently. It also automatically handles cascading removals without repeatedly scanning the entire string.

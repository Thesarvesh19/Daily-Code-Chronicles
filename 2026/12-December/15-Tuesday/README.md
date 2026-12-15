
# 1992. Find All Groups of Farmland

## Problem Description

You are given a 2D binary matrix `land` of size `m x n`, where:

- `0` represents a forest cell.
- `1` represents a farmland cell.

A group of farmland consists of adjacent farmland cells that form a rectangular shape.

Return a 2D array containing the coordinates of each farmland group in the following format:

`[r1, c1, r2, c2]`

Where:
- `r1` = Topmost row.
- `c1` = Leftmost column.
- `r2` = Bottommost row.
- `c2` = Rightmost column.

The groups can be returned in any order.

---

## Approach: Greedy Traversal

We traverse the matrix row by row and column by column.

Whenever we encounter a cell containing `1`:

1. Treat the current cell as the top-left corner of a farmland group.
2. Move downward to find the bottommost row.
3. Move rightward to find the rightmost column.
4. Store the coordinates in the answer.
5. Mark all cells inside the rectangle as visited by changing them to `0`.

Since every farmland group forms a rectangle and groups are separated, this approach correctly identifies each group.

---

## C++ Solution

```cpp
class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size();
        int n = land[0].size();

        vector<vector<int>> ans;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {

                if (land[i][j] == 1) {
                    int r = i;
                    int c = j;

                    // Find bottom row
                    while (r + 1 < m && land[r + 1][j] == 1) {
                        r++;
                    }

                    // Find rightmost column
                    while (c + 1 < n && land[i][c + 1] == 1) {
                        c++;
                    }

                    // Store coordinates
                    ans.push_back({i, j, r, c});

                    // Mark visited cells
                    for (int x = i; x <= r; x++) {
                        for (int y = j; y <= c; y++) {
                            land[x][y] = 0;
                        }
                    }
                }
            }
        }

        return ans;
    }
};
```

---

## Python Solution

```python
class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    r, c = i, j

                    while r + 1 < m and land[r + 1][j] == 1:
                        r += 1

                    while c + 1 < n and land[i][c + 1] == 1:
                        c += 1

                    ans.append([i, j, r, c])

                    for x in range(i, r + 1):
                        for y in range(j, c + 1):
                            land[x][y] = 0

        return ans
```

---

## Java Solution

```java
import java.util.*;

class Solution {
    public int[][] findFarmland(int[][] land) {
        int m = land.length;
        int n = land[0].length;

        List<int[]> ans = new ArrayList<>();

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (land[i][j] == 1) {
                    int r = i, c = j;

                    while (r + 1 < m && land[r + 1][j] == 1) {
                        r++;
                    }

                    while (c + 1 < n && land[i][c + 1] == 1) {
                        c++;
                    }

                    ans.add(new int[]{i, j, r, c});

                    for (int x = i; x <= r; x++) {
                        for (int y = j; y <= c; y++) {
                            land[x][y] = 0;
                        }
                    }
                }
            }
        }

        return ans.toArray(new int[ans.size()][]);
    }
}
```

---

## C Solution

```c
#include <stdlib.h>

int** findFarmland(int** land, int landSize, int* landColSize,
                   int* returnSize, int** returnColumnSizes) {

    int m = landSize;
    int n = landColSize[0];

    int** ans = (int**)malloc(m * n * sizeof(int*));
    *returnColumnSizes = (int*)malloc(m * n * sizeof(int));
    *returnSize = 0;

    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {

            if (land[i][j] == 1) {
                int r = i;
                int c = j;

                while (r + 1 < m && land[r + 1][j] == 1) {
                    r++;
                }

                while (c + 1 < n && land[i][c + 1] == 1) {
                    c++;
                }

                int idx = (*returnSize);

                ans[idx] = (int*)malloc(4 * sizeof(int));

                ans[idx][0] = i;
                ans[idx][1] = j;
                ans[idx][2] = r;
                ans[idx][3] = c;

                (*returnColumnSizes)[idx] = 4;
                (*returnSize)++;

                for (int x = i; x <= r; x++) {
                    for (int y = j; y <= c; y++) {
                        land[x][y] = 0;
                    }
                }
            }
        }
    }

    return ans;
}
```

---

## Example

**Input:**

```text
land = [[1,0,0],
        [0,1,1],
        [0,1,1]]
```

**Output:**

```text
[[0,0,0,0],
 [1,1,2,2]]
```

**Explanation:**

There are two farmland groups:

- First group: Top-left `(0,0)`, bottom-right `(0,0)`.
- Second group: Top-left `(1,1)`, bottom-right `(2,2)`.

---

## Complexity Analysis

Let `m` be the number of rows and `n` be the number of columns.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(m × n) | Each cell is processed at most once. |
| Auxiliary Space | O(1) | No additional data structure is used apart from the output. |

The output array requires O(k) space, where `k` is the number of farmland groups.

---

## Key Concepts Used

- Matrix Traversal
- Greedy Algorithm
- Coordinate Tracking
- 2D Arrays
- In-place Modification

---

## Important Note

All four solutions modify the original input matrix by changing visited farmland cells from `1` to `0`.

---


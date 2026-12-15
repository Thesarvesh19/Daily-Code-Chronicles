
/**
 * Return an array of arrays of size *returnSize.
 * The sizes of the arrays are returned in *returnColumnSizes.
 * Note: Both returned array and *returnColumnSizes must be malloced.
 */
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

                // Find bottom row
                while (r + 1 < m && land[r + 1][j] == 1) {
                    r++;
                }

                // Find rightmost column
                while (c + 1 < n && land[i][c + 1] == 1) {
                    c++;
                }

                // Store farmland coordinates
                int idx = (*returnSize);

                ans[idx] = (int*)malloc(4 * sizeof(int));

                ans[idx][0] = i;
                ans[idx][1] = j;
                ans[idx][2] = r;
                ans[idx][3] = c;

                (*returnColumnSizes)[idx] = 4;
                (*returnSize)++;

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

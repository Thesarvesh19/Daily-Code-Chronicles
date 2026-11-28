#include <stdlib.h>
#include <limits.h>

int cmp(const void* a, const void* b) {
    const int* x = *(const int**)a;
    const int* y = *(const int**)b;
    return (x[1] > y[1]) - (x[1] < y[1]);
}

int maximumSaleItems(int** items, int itemsSize, int* itemsColSize, int budget) {
    int n = itemsSize;
    int maxFactor = n;

    int* freq = (int*)calloc(maxFactor + 1, sizeof(int));
    int minPrice = INT_MAX;

    for (int i = 0; i < n; i++) {
        freq[items[i][0]]++;
        if (items[i][1] < minPrice)
            minPrice = items[i][1];
    }

    int* multiples = (int*)calloc(maxFactor + 1, sizeof(int));

    for (int f = 1; f <= maxFactor; f++) {
        for (int j = f; j <= maxFactor; j += f) {
            multiples[f] += freq[j];
        }
    }

    qsort(items, n, sizeof(int*), cmp);

    int ans = 0;

    for (int i = 0; i < n; i++) {
        int f = items[i][0];
        int p = items[i][1];

        if (p > 2 * minPrice)
            break;

        int freeCount = multiples[f] - 1;

        if (freeCount <= 0)
            continue;

        int take = freeCount < budget / p ? freeCount : budget / p;
        budget -= take * p;
        ans += 2 * take;
    }

    ans += budget / minPrice;

    free(freq);
    free(multiples);

    return ans;
}

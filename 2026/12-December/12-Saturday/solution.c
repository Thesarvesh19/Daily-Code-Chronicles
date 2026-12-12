
#include <stdlib.h>

long long maxProduct(int* nums, int numsSize) {
    long long max1 = 0;
    long long max2 = 0;

    for (int i = 0; i < numsSize; i++) {
        long long val = llabs((long long)nums[i]);

        if (val > max1) {
            max2 = max1;
            max1 = val;
        }
        else if (val > max2) {
            max2 = val;
        }
    }

    return max1 * max2 * 100000LL;
}

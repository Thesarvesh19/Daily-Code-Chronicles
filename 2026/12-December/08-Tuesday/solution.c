
#include <stdlib.h>
#include <limits.h>

int minimumAverageDifference(int* nums, int numsSize) {
    long long totalSum = 0;

    for (int i = 0; i < numsSize; i++) {
        totalSum += nums[i];
    }

    long long prefixSum = 0;
    long long minDiff = LLONG_MAX;
    int answer = 0;

    for (int i = 0; i < numsSize; i++) {
        prefixSum += nums[i];

        long long leftAvg = prefixSum / (i + 1);

        long long rightAvg = 0;

        if (i != numsSize - 1) {
            rightAvg = (totalSum - prefixSum) / (numsSize - i - 1);
        }

        long long diff = llabs(leftAvg - rightAvg);

        if (diff < minDiff) {
            minDiff = diff;
            answer = i;
        }
    }

    return answer;
}

class Solution {
    public int maximumSaleItems(int[][] items, int budget) {
        int n = items.length;
        int maxFactor = n;

        int[] freq = new int[maxFactor + 1];
        int minPrice = Integer.MAX_VALUE;

        for (int[] item : items) {
            freq[item[0]]++;
            minPrice = Math.min(minPrice, item[1]);
        }

        int[] multiples = new int[maxFactor + 1];

        for (int f = 1; f <= maxFactor; f++) {
            for (int j = f; j <= maxFactor; j += f) {
                multiples[f] += freq[j];
            }
        }

        Arrays.sort(items, (a, b) -> Integer.compare(a[1], b[1]));

        int ans = 0;

        for (int[] item : items) {
            int f = item[0];
            int p = item[1];

            if (p > 2 * minPrice)
                break;

            int freeCount = multiples[f] - 1;

            if (freeCount <= 0)
                continue;

            int take = Math.min(freeCount, budget / p);
            budget -= take * p;
            ans += 2 * take;
        }

        ans += budget / minPrice;

        return ans;
    }
}

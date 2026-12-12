
public class Solution {
    public long MaxProduct(int[] nums) {
        long max1 = 0;
        long max2 = 0;

        foreach (int num in nums) {
            long val = Math.Abs((long)num);

            if (val > max1) {
                max2 = max1;
                max1 = val;
            }
            else if (val > max2) {
                max2 = val;
            }
        }

        return max1 * max2 * 100000L;
    }
}

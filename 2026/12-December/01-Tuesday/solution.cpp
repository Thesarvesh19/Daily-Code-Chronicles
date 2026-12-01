class Solution {
public:
    long long nthUglyNumber(int n, int a, int b, int c) {
        long long A = a, B = b, C = c;

        long long ab = lcm(A, B);
        long long ac = lcm(A, C);
        long long bc = lcm(B, C);
        long long abc = lcm(ab, C);

        long long left = 1, right = 2000000000LL;

        while (left < right) {
            long long mid = left + (right - left) / 2;

            long long count = mid / A + mid / B + mid / C
                            - mid / ab - mid / ac - mid / bc
                            + mid / abc;

            if (count >= n)
                right = mid;
            else
                left = mid + 1;
        }

        return left;
    }

private:
    long long lcm(long long x, long long y) {
        return x / gcd(x, y) * y;
    }

    long long gcd(long long x, long long y) {
        return y == 0 ? x : gcd(y, x % y);
    }
};

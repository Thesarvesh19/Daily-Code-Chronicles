#include <cctype>
#include <string>

class Solution {
public:
    int secondHighest(std::string s) {
        int first = -1, second = -1;
        for (unsigned char c : s) {
            if (std::isdigit(c)) {
                int d = c - '0';
                if (d > first) {
                    second = first;
                    first = d;
                } else if (d < first && d > second) {
                    second = d;
                }
            }
        }
        return second;
    }
};


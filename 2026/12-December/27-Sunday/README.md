# 3894. Traffic Signal Color

## Problem Overview
Given an integer `timer` representing the signal timer value, return the corresponding traffic signal color based on the following rules:

| `timer` Value | Output |
| :--- | :--- |
| `0` | `"Green"` |
| `30` | `"Orange"` |
| `30 < timer <= 90` | `"Red"` |
| Any other value | `"Invalid"` |

---

## Approach
Use simple conditional checks to map the `timer` value to the correct color string:
1. Check if `timer == 0` -> return `"Green"`.
2. Check if `timer == 30` -> return `"Orange"`.
3. Check if `timer` is in the range `(30, 90]` -> return `"Red"`.
4. Otherwise -> return `"Invalid"`.

## Complexity Analysis
- **Time Complexity:** $O(1)$ — performs a fixed number of comparisons.
- **Space Complexity:** $O(1)$ — uses no extra space.

---

## Solutions

### Python 3
```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
```

### C++
```cpp
class Solution {
public:
    string trafficSignal(int timer) {
        if (timer == 0) return "Green";
        if (timer == 30) return "Orange";
        if (timer > 30 && timer <= 90) return "Red";
        return "Invalid";
    }
};
```

### C#
```csharp
public class Solution {
    public string TrafficSignal(int timer) {
        if (timer == 0) return "Green";
        if (timer == 30) return "Orange";
        if (timer > 30 && timer <= 90) return "Red";
        return "Invalid";
    }
}
```

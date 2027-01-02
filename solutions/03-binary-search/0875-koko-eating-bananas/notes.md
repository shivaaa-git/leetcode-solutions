# 875. Koko Eating Bananas

Difficulty: Medium | Topics: Array, Binary Search
Link: https://leetcode.com/problems/koko-eating-bananas/
Solved: 2027-01-02

### 875. Koko Eating Bananas

Binary search the eating speed between `ceil(sum(piles) / h)` and `max(piles)`. Because total hours decrease monotonically as speed increases, set `right = mid` whenever `hours <= h` to land on the minimum valid speed.
- **Time:** `O(n log m)` where `n = len(piles)` and `m = max(piles)`
- **Space:** `O(1)`
- **Edge cases:** Integer ceiling `(x - 1) // k + 1` avoids float precision issues, and `left >= 1` (when `piles[i] >= 1`) prevents dividing by `mid = 0`. When `h == len(piles)`, it converges to `max(piles)`.

# 278. First Bad Version

Difficulty: Easy | Topics: Binary Search, Interactive
Link: https://leetcode.com/problems/first-bad-version/
Solved: 2026-12-30

## LC 278: First Bad Version

- **Idea:** Binary search for the first bad version in a monotonic good-then-bad range. If `mid` is bad, keep it as a candidate (`right = mid`); otherwise move past it (`left = mid + 1`).
- **Complexity:** `O(log n)` time, `O(1)` space.
- **Edge cases:** Using `left < right` instead of `<=` avoids an infinite loop on `right = mid` and naturally handles `n = 1` without entering the loop. Computing `left + (right - left) // 2` also prevents integer overflow in fixed-width integer languages.

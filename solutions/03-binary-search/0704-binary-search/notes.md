# 704. Binary Search

Difficulty: Easy | Topics: Array, Binary Search
Link: https://leetcode.com/problems/binary-search/
Solved: 2026-12-28

## LC 704: Binary Search

Maintain inclusive bounds `left = 0` and `right = len(nums) - 1`, checking `mid` against `target` each step. Because `nums` is sorted, discard half the search space by moving `left = mid + 1` or `right = mid - 1`.

- **Complexity:** Time `O(log n)`, Space `O(1)`
- **Edge cases:** Use `left <= right` (not `<`) so a single remaining element at `left == right` gets checked, and update bounds by `mid + 1` / `mid - 1` to avoid infinite loops when `target` is missing.

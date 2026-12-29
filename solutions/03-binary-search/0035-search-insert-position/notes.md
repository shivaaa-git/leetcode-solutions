# 35. Search Insert Position

Difficulty: Easy | Topics: Array, Binary Search
Link: https://leetcode.com/problems/search-insert-position/
Solved: 2026-12-29

## LC 35: Search Insert Position
- **Idea:** Run standard binary search on `nums` to find `target`. If the loop finishes without a match, `left` lands on the exact index where `target` should be inserted.
- **Complexity:** `O(log n)` time, `O(1)` space.
- **Edge cases:**
  - If `target` is smaller than all elements, `left` stays `0`; if larger than all elements, `left` ends at `len(nums)`.
  - Keep `while left <= right` (not `<`) with `right = len(nums) - 1`, otherwise inserting after a single-element range fails (`left` never advances past `mid`).

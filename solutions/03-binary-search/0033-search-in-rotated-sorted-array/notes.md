# 33. Search in Rotated Sorted Array

Difficulty: Medium | Topics: Array, Binary Search
Link: https://leetcode.com/problems/search-in-rotated-sorted-array/
Solved: 2027-01-01

### LeetCode #33: Search in Rotated Sorted Array
- **Core idea:** Splitting a rotated sorted array at `mid` always leaves at least one half properly sorted. Check which half is sorted, see if `target` falls inside its bounds, and binary search the appropriate half.
- **Complexity:** `O(log n)` time, `O(1)` space.
- **Tricky edge cases:**
  - Use `<=` in `nums[left] <= nums[mid]`: when 2 elements remain, `mid == left`, so `<` would take the `else` branch and drop `nums[right]` on rotated pairs like `[3, 1]` with `target = 1`.
  - Keep `<=` on the outer range checks (`nums[left] <= target` and `target <= nums[right]`) so a `target` sitting at `left` or `right` isn't skipped.
  - Assumes distinct values (duplicates like `[1, 0, 1, 1, 1]` break the `nums[left] <= nums[mid]` check, which is LeetCode #81).

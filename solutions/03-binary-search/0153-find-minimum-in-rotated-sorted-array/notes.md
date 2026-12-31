# 153. Find Minimum in Rotated Sorted Array

Difficulty: Medium | Topics: Array, Binary Search
Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
Solved: 2026-12-31

# LC 153: Find Minimum in Rotated Sorted Array
- **Core idea:** Binary search by comparing `nums[mid]` against `nums[right]` to find which side holds the drop. If `nums[mid] > nums[right]`, the minimum is strictly to the right (`left = mid + 1`), otherwise `mid` itself could be the minimum (`right = mid`).
- **Complexity:** `O(log n)` time, `O(1)` space.
- **Edge cases:** Comparing against `nums[right]` instead of `nums[left]` handles unrotated arrays (like `[1, 2, 3]`) without a separate check, and 1-element arrays skip the loop and return `nums[0]`.
- **Gotchas:** Keep `while left < right` (not `<=`) because `right = mid` would loop forever when `left == right`; assumes unique values (duplicates break this, see LC 154).

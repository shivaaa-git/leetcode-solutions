# 167. Two Sum II - Input Array Is Sorted

- **Difficulty:** Medium
- **Topics:** Array, Two Pointers, Binary Search
- **Link:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
- **Solved:** 2026-12-22

# LeetCode #167: Two Sum II - Input Array Is Sorted (Medium)

## Approach
Use two pointers initialized at the ends of the sorted `numbers` array (`left = 0`, `right = len(numbers) - 1`) and converge inward while `left < right`. Because the array is sorted in non-decreasing order, if `numbers[left] + numbers[right]` is less than `target`, incrementing `left` increases the sum; if it is greater than `target`, decrementing `right` decreases the sum. Each step safely eliminates one impossible boundary element until the unique pair is found and returned as 1-indexed positions `[left + 1, right + 1]`.

## Time Complexity
- **O(n)**: `left` only increments and `right` only decrements, so the `while left < right` loop performs at most $n - 1$ constant-time iterations where $n = \text{len}(\text{numbers})$.

## Space Complexity
- **O(1)**: Only a fixed number of scalar variables (`left`, `right`, `current_sum`) are allocated beyond the input array and the 2-element output list.

## Edge Cases
- **Duplicate values forming the target** (e.g., `[3, 3]`, `target = 6`): The strict `left < right` guard ensures the same element is never paired with itself while still allowing distinct duplicate indices.
- **Negative numbers and zeros**: Pointer adjustments rely only on relative ordering (`current_sum < target` vs. `>`), so mixed negative, zero, and positive values work identically without special handling.
- **Minimum-length input or missing pair**: A 2-element array is evaluated in a single iteration, and if no valid pair exists, the loop terminates cleanly and falls back to `return []`.

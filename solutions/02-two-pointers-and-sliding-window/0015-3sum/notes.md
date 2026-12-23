# 15. 3Sum

- **Difficulty:** Medium
- **Topics:** Array, Two Pointers, Sorting
- **Link:** https://leetcode.com/problems/3sum/
- **Solved:** 2026-12-23

```markdown
# LeetCode #15: 3Sum (Medium)

## Approach
Sort `nums` in ascending order, then fix each element `nums[i]` and search the subarray to its right for pairs summing to `-nums[i]` using two inward-moving pointers (`left` and `right`). Because the array is sorted, moving `left` rightward strictly non-decreases the sum and moving `right` leftward strictly non-increases it, guaranteeing all valid pairs are found in linear time per `i` and allowing early termination once `nums[i] > 0`. Skipping consecutive duplicate values at `i` (before searching) and at `left` and `right` (after recording a match) ensures unique triplets without needing a hash set.

## Time Complexity
**$O(n^2)$**: Sorting takes $O(n \log n)$, and the outer loop runs up to $n - 2$ times with an $O(n)$ two-pointer scan per iteration, which dominates at $O(n^2)$.

## Space Complexity
**$O(1)$** auxiliary space excluding the output list `res` and sorting overhead (**$O(n)$** worst-case auxiliary space if accounting for Python's in-place Timsort).

## Edge Cases
- **Arrays with `< 3` elements:** `range(n - 2)` does not execute and cleanly returns `[]`.
- **All-zero or repeated-value inputs (e.g., `[0, 0, 0, 0]`):** Deduplication at `i`, `left`, and `right` emits `[0, 0, 0]` exactly once rather than skipping it or producing duplicates.
- **No valid zero-sum triplets / all positive numbers:** `if nums[i] > 0: break` halts the loop immediately once the smallest candidate exceeds `0`.
```

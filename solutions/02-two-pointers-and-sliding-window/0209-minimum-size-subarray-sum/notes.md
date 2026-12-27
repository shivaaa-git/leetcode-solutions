# 209. Minimum Size Subarray Sum

Difficulty: Medium | Topics: Array, Binary Search, Sliding Window, Prefix Sum
Link: https://leetcode.com/problems/minimum-size-subarray-sum/
Solved: 2026-12-27

### LC 209: Minimum Size Subarray Sum
- **Idea:** Expand a sliding window with `right` by adding `num` to `window_sum`. Whenever `window_sum >= target`, update `min_len` with `right - left + 1` and shrink from `left` until the sum drops below `target`.
- **Complexity:** `O(n)` time (`left` and `right` each advance at most `n` times), `O(1)` space.
- **Edge case:** Initialize `min_len = len(nums) + 1` as a sentinel so `min_len > len(nums)` returns `0` when no subarray reaches `target`.
- **Gotcha:** Works because all `nums` are positive, so moving `left` forward strictly shrinks `window_sum` (breaks if negatives are allowed).

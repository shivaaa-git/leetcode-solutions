# 283. Move Zeroes

- **Difficulty:** Easy
- **Topics:** Array, Two Pointers
- **Link:** https://leetcode.com/problems/move-zeroes/
- **Solved:** 2026-12-21

### LeetCode #283: Move Zeroes (Easy)

- **Approach**: Use two pointers (`insert_pos` and `i`) in a single pass to partition `nums` in-place. `insert_pos` tracks the boundary where the next non-zero element belongs, maintaining the invariant that `nums[:insert_pos]` holds all seen non-zero elements in their original relative order and `nums[insert_pos:i]` contains only zeroes. Whenever `nums[i]` is non-zero, it is swapped with `nums[insert_pos]` (skipping the redundant self-swap when `i == insert_pos`), and `insert_pos` advances by `1`, naturally pushing zeroes toward the end.
- **Time Complexity**: $O(n)$, where $n = \text{len}(\text{nums})$. The loop visits each index once, and each swap performs $O(1)$ work.
- **Space Complexity**: $O(1)$ auxiliary space. The array is modified in-place using only two index variables (`insert_pos` and `i`).
- **Edge Cases**:
  - **No zeroes** (e.g., `[1, 2, 3]`): `i == insert_pos` at every iteration, so the `i != insert_pos` guard avoids unnecessary writes/swaps.
  - **All zeroes** (e.g., `[0, 0, 0]`): `nums[i] != 0` never triggers, leaving `insert_pos` at `0` with no swaps.
  - **Single element or leading zeroes** (e.g., `[0]`, `[0, 0, 1]`): Single-element lists remain unchanged; leading zeroes are swapped past the first non-zero element while preserving non-zero order.

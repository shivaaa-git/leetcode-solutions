# 11. Container With Most Water

- **Difficulty:** Medium
- **Topics:** Array, Two Pointers, Greedy
- **Link:** https://leetcode.com/problems/container-with-most-water/
- **Solved:** 2026-12-24

# LeetCode #11: Container With Most Water (Medium)

- **Approach**: Initialize two pointers, `left` at `0` and `right` at `len(height) - 1`, to start with the maximum possible width. In each iteration, compute the area bounded by the shorter wall (`min(height[left], height[right]) * (right - left)`) and update `max_water`. Then move the pointer at the shorter wall inward, because keeping it fixed while narrowing the width can never increase the container's height ceiling (`height[shorter]`) and therefore can only produce a smaller area.
- **Time Complexity**: $O(n)$, where $n = \text{len}(\text{height})$. Each iteration performs $O(1)$ work and advances either `left` or `right` by one position until they meet.
- **Space Complexity**: $O(1)$, using only a fixed set of scalar variables (`left`, `right`, `max_water`, `width`, `area`) with no extra data structures.
- **Edge Cases**:
  - **Minimum length (`n = 2`)**: e.g., `[1, 1]` or `[4, 2]`: executes one iteration with `width = 1` and returns `min(height[0], height[1])`.
  - **Zero-height lines**: e.g., `[0, 0]` or `[0, 5, 0]`: yields `0` area without indexing issues, and initializing `max_water = 0` safely handles cases where no positive volume can be trapped.
  - **Equal endpoint heights (`height[left] == height[right]`)**: the `else` branch decrements `right`; any sub-interval reusing either current endpoint has strictly smaller width and at most the same height, so advancing one pointer cannot skip a better solution.

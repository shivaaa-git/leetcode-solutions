# 3. Longest Substring Without Repeating Characters

- **Difficulty:** Medium
- **Topics:** Hash Table, String, Sliding Window
- **Link:** https://leetcode.com/problems/longest-substring-without-repeating-characters/
- **Solved:** 2026-12-25

## LeetCode #3: Longest Substring Without Repeating Characters (Medium)

### Approach
Use a variable-size sliding window `[left, right]` paired with a hash map (`last_seen`) that stores each character's most recent index. As `right` scans `s`, if `ch` already exists in `last_seen` at an index `>= left`, `left` jumps directly to `last_seen[ch] + 1` to drop the earlier occurrence in $O(1)$ time instead of shrinking step-by-step. Updating `last_seen[ch] = right` and taking the maximum of `right - left + 1` ensures the window always contains unique characters and finds the longest valid substring in one pass.

### Time Complexity
- **$O(n)$**, where $n$ is the length of `s`. `right` visits each character once, `left` only moves forward, and dictionary lookups/updates take $O(1)$ average time.

### Space Complexity
- **$O(\min(n, \Sigma))$**, where $\Sigma$ is the size of the character set. `last_seen` stores at most one entry per distinct character encountered in `s`.

### Edge Cases
- **Empty string (`""`)**: The loop does not execute and `max_len` remains `0`.
- **All identical characters (e.g., `"bbbb"`)**: `left` advances to `right` on every iteration after the first, keeping `max_len` at `1`.
- **Duplicate outside the active window (e.g., `"abba"`)**: The `last_seen[ch] >= left` guard prevents `left` from moving backward when encountering the second `'a'` after `left` has already moved past index `0`.

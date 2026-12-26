# 424. Longest Repeating Character Replacement

Difficulty: Medium | Topics: Hash Table, String, Sliding Window
Link: https://leetcode.com/problems/longest-repeating-character-replacement/
Solved: 2026-12-26

```markdown
# LC 424: Longest Repeating Character Replacement

- **Core idea:** Expand a sliding window `[left, right]` while tracking `max_freq`, the highest single-char count seen in a window so far. When `right - left + 1 - max_freq > k`, shift `left` by 1 instead of shrinking with a `while` loop, so the window size never decreases and `len(s) - left` gives the max length.
- **Complexity:** `O(n)` time, `O(1)` space (26-int array for `'A'` to `'Z'`).
- **Edge cases:** Leaving `max_freq` stale when `left` advances is safe because only a larger `max_freq` can yield a wider valid window. Also handles `k = 0` and `len(s) <= 1` (or `""`) without special cases.
```

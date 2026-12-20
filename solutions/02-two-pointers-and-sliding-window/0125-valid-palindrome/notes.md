# 125. Valid Palindrome

- **Difficulty:** Easy
- **Topics:** Two Pointers, String
- **Link:** https://leetcode.com/problems/valid-palindrome/
- **Solved:** 2026-12-20

### LeetCode #125: Valid Palindrome (Easy)

#### Approach
Use two converging pointers initialized at both ends of `s` (`left = 0`, `right = len(s) - 1`). On each iteration of `while left < right`, inner loops skip non-alphanumeric characters (`not .isalnum()`) while preserving `left < right` so the pointers cannot cross out of bounds. The remaining characters are compared case-insensitively via `.lower()`; any mismatch returns `False` immediately, whereas a match advances both pointers inward. Completing the loop means every valid mirrored pair matched, so the function returns `True`.

#### Time Complexity
**$O(n)$**, where $n = \text{len}(s)$. `left` only increments and `right` only decrements until they meet, so each character is inspected at most once, and `.isalnum()` / `.lower()` on single characters take $O(1)$ time.

#### Space Complexity
**$O(1)$** auxiliary space. Comparison happens in-place on `s` using only two integer indices (`left`, `right`) rather than constructing an $O(n)$ filtered or reversed copy of the string.

#### Edge Cases
- **Empty or punctuation-only strings** (e.g., `""`, `".,! "`): Either the outer loop is skipped (`len(s) <= 1`) or the inner loops advance `left` to `right`, exiting cleanly and returning `True`.
- **Single-character strings** (e.g., `"a"`, `"?"`): `left == right` (`0 == 0`), so the outer `while left < right` loop never runs and `True` is returned.
- **Alphanumeric digits with mixed case** (e.g., `"0P"`, `"A1b1a"`): `isalnum()` retains digits as valid palindrome characters and `.lower()` normalizes letters without altering digits (so `"0P"` correctly returns `False`).

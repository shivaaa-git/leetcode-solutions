# LeetCode 424: Longest Repeating Character Replacement (Medium)
# https://leetcode.com/problems/longest-repeating-character-replacement/

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = [0] * 26
        left = 0
        max_freq = 0
        base = ord("A")

        for right, ch in enumerate(s):
            idx = ord(ch) - base
            counts[idx] += 1
            if counts[idx] > max_freq:
                max_freq = counts[idx]

            if right - left + 1 - max_freq > k:
                counts[ord(s[left]) - base] -= 1
                left += 1

        return len(s) - left

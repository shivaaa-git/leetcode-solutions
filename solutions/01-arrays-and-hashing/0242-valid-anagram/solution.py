# LeetCode 242. Valid Anagram (Easy)
# URL: https://leetcode.com/problems/valid-anagram/
# Date: 2026-12-12

from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        return Counter(s) == Counter(t)

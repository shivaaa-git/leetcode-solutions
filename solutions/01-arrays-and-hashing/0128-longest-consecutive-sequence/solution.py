# LeetCode 128. Longest Consecutive Sequence (Medium)
# URL: https://leetcode.com/problems/longest-consecutive-sequence/
# Date: 2026-12-18

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        best = 0
        for num in num_set:
            if num - 1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                if length > best:
                    best = length
        return best


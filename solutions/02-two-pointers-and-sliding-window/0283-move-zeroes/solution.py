# LeetCode 283. Move Zeroes (Easy)
# URL: https://leetcode.com/problems/move-zeroes/
# Date: 2026-12-21

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        insert_pos = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                if i != insert_pos:
                    nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1

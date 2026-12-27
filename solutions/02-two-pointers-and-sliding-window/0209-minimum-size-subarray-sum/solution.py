# LeetCode 209: Minimum Size Subarray Sum (Medium)
# https://leetcode.com/problems/minimum-size-subarray-sum/

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        window_sum = 0
        min_len = len(nums) + 1

        for right, num in enumerate(nums):
            window_sum += num
            while window_sum >= target:
                curr_len = right - left + 1
                if curr_len < min_len:
                    min_len = curr_len
                window_sum -= nums[left]
                left += 1

        return 0 if min_len > len(nums) else min_len

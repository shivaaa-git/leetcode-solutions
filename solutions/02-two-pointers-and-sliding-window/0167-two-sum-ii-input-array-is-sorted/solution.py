# LeetCode 167. Two Sum II - Input Array Is Sorted (Medium)
# URL: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Date: 2026-12-22

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]
            if current_sum == target:
                return [left + 1, right + 1]
            if current_sum < target:
                left += 1
            else:
                right -= 1

        return []

# LeetCode 11. Container With Most Water (Medium)
# URL: https://leetcode.com/problems/container-with-most-water/
# Date: 2026-12-24

class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0

        while left < right:
            width = right - left
            if height[left] < height[right]:
                area = height[left] * width
                left += 1
            else:
                area = height[right] * width
                right -= 1

            if area > max_water:
                max_water = area

        return max_water

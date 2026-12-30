class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # area = width * shortest height 

        left = 0 
        right = len(heights) - 1
        max_area = 0 

        while left < right:
            if heights[left] > heights[right]:
                max_area = max(max_area, (right - left) * heights[right])
                right -= 1
            elif heights[right] >= heights[left]:
                max_area = max(max_area, (right - left) * heights[left])
                left += 1

        return max_area

        
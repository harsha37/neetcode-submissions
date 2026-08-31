class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        result = float("-inf")
        while l < r:
            length = min(heights[l], heights[r])
            breadth = r - l
            area = length * breadth
            result = max(area, result)
            if heights[l] == length:
                l += 1
            else:
                r -= 1
        return result
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        for i in range(len(heights)):
            for j in range(i,len(heights)):
                if heights[i] != heights[j]:
                    length = min(heights[i],heights[j])
                else:
                    length = heights[i]
                breadth = j-i
                area = length * breadth
                result = max(result,area)
                print(heights[i],heights[j],length, breadth, result)
        return result


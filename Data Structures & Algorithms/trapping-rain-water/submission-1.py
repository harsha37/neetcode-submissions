class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = []
        right_max = []
        l = r = 0
        for i in range(len(height)):
            left_max.append(l)
            l = max(l,height[i])
        for j in range(len(height)):
            k = -j - 1
            right_max.append(r)
            r = max(r,height[k])
        right_max.reverse()
        result = 0
        print(left_max, '\n',right_max)
        for i in range(len(height)):
            sum = min(left_max[i],right_max[i])-height[i]
            if sum > 0:
                result += sum
                print(i, height[i],min(left_max[i],right_max[i]), sum)
        print(result)
        return result
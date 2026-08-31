class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0
        compare = set(nums)
        for i in range(len(nums)):
            cursor, streak = nums[i], 0
            while cursor in compare:
                streak +=1
                cursor +=1
            if streak > result:
                result = streak
        return result
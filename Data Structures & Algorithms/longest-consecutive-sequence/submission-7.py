class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sett = set(nums)
        maxx = float("-inf")
        for ele in nums:
            if ele-1 in sett:
                continue
            tmp = 0
            while ele in sett:
                tmp += 1
                ele += 1
            maxx = max(maxx, tmp)
        return maxx
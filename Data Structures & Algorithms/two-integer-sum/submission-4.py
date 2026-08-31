class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(0,len(nums)):
            j = target - nums[i]
            if nums[i+1] != j:
                for k in range(i+1,len(nums)):
                    if nums[k] == j:
                        return [i,k]
            else: return [i, i+1]
             
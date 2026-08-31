class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index = {}
        for i in range(0,len(nums)):
            j = target - nums[i]
            if j in index:
                return [index[j],i]
                print(j)
            else:
                index[nums[i]] = i
                
             
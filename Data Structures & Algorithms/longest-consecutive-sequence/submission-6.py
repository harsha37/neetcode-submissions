class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        nums_set = set(nums)
        i = 0
        if nums:
            check = nums[i]
        result,placeholder = 0,0
        while len(nums_set) != 0:
            if check in nums_set:
                print(check)
                print(nums_set)
                placeholder += 1
                nums_set.remove(check)
                negative = check - 1
                positive = check + 1

                if negative in nums_set:
                    check -= 1
                elif positive in nums_set:
                    check += 1
                else:
                    result = max(result, placeholder)
                    placeholder = 0
            else:
                i += 1
                check = nums[i]
        return result
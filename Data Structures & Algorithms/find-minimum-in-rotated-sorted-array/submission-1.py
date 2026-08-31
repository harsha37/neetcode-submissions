class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        # if len(nums) < 2:
        #     return nums[0]
        while l <= r:
            mid = (r+l)//2
            if l == mid == r:
                return nums[mid]
                
            if nums[mid] > nums[r]:
                l = mid + 1

            else:
                r = mid
        
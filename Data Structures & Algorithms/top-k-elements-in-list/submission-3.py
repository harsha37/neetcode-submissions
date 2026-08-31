class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #12:05
        count = {}
        frequency = [[] for i in range(0,len(nums)+1)]
        for i in range(0,len(nums)):
            count[nums[i]] = 1 + count.get(nums[i],0)
        for key,val in count.items():
            frequency[val].append(key)
        print(frequency)
        i = 0
        result = []
        for i in range(len(frequency)-1, 0, -1):
            for i in frequency[i]:
                result.append(i)
                if len(result) == k:
                    return result



        

                
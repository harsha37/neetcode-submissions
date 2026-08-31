class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        ordered_list = [[] for _ in range(len(nums)+2)]
        for i in nums:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1
        for key, val in count.items():
            ordered_list[val].append(key)
        result = []
        for ele in ordered_list:
            if ele:
                result.extend(ele)
        return result[-1:-k-1:-1]
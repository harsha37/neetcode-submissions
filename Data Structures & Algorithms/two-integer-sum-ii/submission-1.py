class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            second = target - numbers[i]
            if second in set(numbers):
                for j in range(i,len(numbers)):
                    if second == numbers[j]:
                        return [i+1,j+1]
        return []

            


        
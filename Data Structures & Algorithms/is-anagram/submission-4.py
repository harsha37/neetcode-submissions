class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t_array = [i for i in t]
        if len(s) == len(t):
            for i in s:
                if i in t_array:
                    t_array.remove(i)
                else:
                    return False
            return True
        else:
            return False
            
        
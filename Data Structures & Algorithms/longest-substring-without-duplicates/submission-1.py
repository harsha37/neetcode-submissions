class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        sett = set()
        summ = 0
        maxx = 0
        l = r = 0
        for ele in s:
            if ele in sett:
                while ele in sett:
                    sett.remove(s[l])
                    summ -= 1
                    l += 1
            sett.add(ele)
            summ += 1
            maxx = max(maxx, summ)
            print(summ, maxx, l-r+1)
        maxx = max(maxx, r-l+1)
        
        return maxx
        


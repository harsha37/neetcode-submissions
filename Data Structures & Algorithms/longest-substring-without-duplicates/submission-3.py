class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        if not s:
            return longest
        sett = set()
        l = 0
        r = 0
        while r < len(s):
            if s[r] not in sett:
                longest = max(longest, (r-l)+1)
                sett.add(s[r])
                r += 1
                print(sett)
            else:
                while l <= r and s[r] in sett:
                    sett.remove(s[l])
                    l += 1
        return longest


            
            

            
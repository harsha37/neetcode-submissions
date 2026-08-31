class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
        if len(t) > len(s):
            return ""


        values_t = dict()
        values_s = dict()
        result = [-1, -1]
        length = float("inf")
        for item in t:
            if item in values_t:
                values_t[item]+=1
            else:
                values_t[item] = 1

        for key in values_t.keys():
            values_s[key] = 0
        count_t = len(values_t)
        count_s = 0
        l = 0

        for r in range(len(s)):
            if s[r] not in values_t:
                continue
            values_s[s[r]] += 1

            if values_s[s[r]] == values_t[s[r]]:
                count_s += 1
            print(count_s, count_t)
            while count_s >= count_t:
                
                if (r-l)+1 < length:
                    result[0], result[1] = l, r
                    length = (r-l)+1
                if s[l] in values_s:
                    values_s[s[l]] -= 1
                    if values_s[s[l]] < values_t[s[l]]:
                        count_s -= 1
                l += 1
                print(result)

        if length == float("inf"):
            return ""
        
        return str(s[result[0]:result[1]+1])
            



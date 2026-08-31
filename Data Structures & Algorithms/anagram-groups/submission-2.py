class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = dict()
        for i in strs:
            if str(sorted(i)) in count:
                tmp = count[str(sorted(i))]
                tmp.append(i)
                count[str(sorted(i))] = tmp
            else:
                tmp = str(sorted(i))
                count[tmp] = [i]
            print(count)
        print(count)
        return list(count.values())
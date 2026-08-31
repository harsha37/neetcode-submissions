class Solution:
    def isPalindrome(self, s: str) -> bool:
        strr = "".join(i.lower() for i in s if i.isalnum())
        i,j = 0,len(strr)-1
        print(i,j,strr)
        while i <= j:
            if strr[i] == strr[j]:
                i += 1
                j -= 1
                
            else:
                return False
        return True
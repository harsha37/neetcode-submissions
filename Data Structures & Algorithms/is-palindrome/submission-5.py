class Solution:
    def isPalindrome(self, s: str) -> bool:
        refined = list(s)
        refined = [i.lower() for i in refined if i.isalnum()]
        left , right = 0, len(refined)-1
        while left <= right:
            if refined[left] == refined[right]:
                left += 1
                right -= 1
                continue
            return False
        return True
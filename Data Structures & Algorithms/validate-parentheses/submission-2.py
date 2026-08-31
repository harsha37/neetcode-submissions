class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)<2 or not s:
            return False
        brackets = {"{":"}", "(":")","[":"]"}
        stack = []

        for item in s:
            if item in brackets:
                stack.append(item)
            else:
                if stack and brackets[stack[-1]] == item:
                    stack.pop()
                    continue
                return False
        return True if not stack else False

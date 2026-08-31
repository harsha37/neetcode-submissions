class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        alpha = [0]*26
        l, r = 0, 0
        longest = float("-inf")
        curr_repeat = 0
        window = 0
        while r < len(s):
            alpha[ord("A")-ord(s[r])] += 1
            curr_repeat = max(alpha)
            window = (r-l)+1

            if (window-curr_repeat) > k:
                alpha[ord("A")-ord(s[l])] -= 1
                window = (r-l)+1
                curr_repeat = max(alpha)
                l += 1
            longest = max(longest, (r-l)+1)
            r += 1
        return longest

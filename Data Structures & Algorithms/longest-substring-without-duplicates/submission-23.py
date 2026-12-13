class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        L,R = 0,0   
        count = 0
        window = set()
        res = 0

        for R in range(len(s)):

            while s[R] in window:
                window.remove(s[L])
                count -= 1
                L += 1

            window.add(s[R])
            count += 1
            res = max(res,count)
        return res
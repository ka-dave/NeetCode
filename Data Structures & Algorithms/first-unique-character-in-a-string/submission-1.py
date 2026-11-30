class Solution:
    def firstUniqChar(self, s: str) -> int:
        res = {}
        for i in s:
            res[i] = res.get(i,0) + 1
    
        for index, char in enumerate(s):
            if res[char] == 1:
                return index
        return -1
class Solution:
    def firstUniqChar(self, s: str) -> int:
        res = {}
        for i in s:
            res[i] = res.get(i,0) + 1
    
        for key, value in res.items():
            if value == 1:
                return s.index(key)
        return -1
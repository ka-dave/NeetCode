class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        
        h = {}
        res = []

        if len(s) == 10:
            return []

        for i in range(len(s)):
            if len(s[i:i+10]) == 10:
                h[s[i:i+10]] = h.get(s[i:i+10], 0) + 1
            else:
                break
        
        for k,v in h.items():
            if v > 1:
                res.append(k)
        
        return res



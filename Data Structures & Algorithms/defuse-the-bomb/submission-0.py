class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
    
        res = []

        if k == 0:
            res = [0] * len(code)
            return res
        
        elif k > 0:
            for i in range(len(code)):
                s = 0
                for j in range(k):    
                    next_index = (i + j + 1) % len(code)
                    s += code[next_index]
                res.append(s)
            return res
        
        elif k < 0:
            for i in range(len(code)):
                s = 0
                for j in range(abs(k)):    
                    next_index = (i - j - 1) % len(code)
                    s += code[next_index]
                res.append(s)
            return res

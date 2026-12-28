from itertools import permutations

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        res = []
        h = {}
        temp_h = {}
        for i in s1:
            h[i] = h.get(i, 0) + 1

        L = 0
        temp = ''
        for R in range(len(s2)):
            temp += s2[R]
            temp_h[s2[R]] = temp_h.get(s2[R], 0) + 1
            
            if temp_h == h:
                    return True

            if R - L + 1 == len(s1):                
                leaving = s2[L]
                temp_h[leaving] -= 1
                if temp_h[leaving] == 0:
                    temp_h.pop(leaving)
                
                temp = temp[1:]
                L += 1

        return False

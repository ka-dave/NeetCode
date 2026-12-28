from itertools import permutations

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        res = []
        h = {}
        for i in s1:
            h[i] = h.get(i, 0) + 1

        L = 0
        temp = ''
        for R in range(len(s2)):
            temp += s2[R]

            temp_h = {}
            for j in temp:
                temp_h[j] = temp_h.get(j,0) + 1

            if temp_h == h:
                return True

            if R - L + 1 == len(s1):
                temp = temp[1:]
                L += 1
                
        return False
                

                
            
            
                


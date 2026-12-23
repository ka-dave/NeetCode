class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        
        L = 0
        window = 0
        hashmap_p = {}
        temp = []
        res = []
        present = False

        for char in p:
            hashmap_p[char] = hashmap_p.get(char, 0) + 1

        for R in range(len(s)):
            temp.append(s[R])

            if R - L + 1 == len(p):
                remaining = hashmap_p.copy()
                for i in temp:
                    if i in remaining and remaining[i] >= 1:
                        remaining[i] -= 1
                        present = True
                    else:
                        present = False
                        break

                if present == True:
                    res.append(L)
                temp.pop(0)
                L += 1

        return res

class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        
        L,R = 0,0
        count = 0
        res = []

        for R in range(len(blocks)):
            if blocks[R] == 'W':
                count += 1
            
            if R - L + 1 >= k:
                res.append(count)
                if blocks[L] == 'W':
                    count -= 1
                L += 1

        res.sort()
        return res[0]

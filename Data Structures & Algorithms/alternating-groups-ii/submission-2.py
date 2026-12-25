class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        
        L = 0
        count = 0

        for R in range(1, len(colors)+k-1):
            if colors[R % len(colors)] == colors[(R-1) % len(colors)]:
                L = R
            
            if R - L + 1 == k:
                count += 1
                L += 1
                
        return count
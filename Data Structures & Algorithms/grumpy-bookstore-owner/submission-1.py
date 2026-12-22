class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        L,R = 0,0
        most_satisfied = 0
        diff = 0
        total = 0

        for R in range(len(customers)):
            if grumpy[R] == 1:
                diff += customers[R]
            
            if grumpy[R] == 0:
                total += customers[R]
            
            if R - L + 1 == minutes:
                most_satisfied = max(most_satisfied, diff)
                if grumpy[L] == 1:
                    diff -= customers[L]
                L += 1
        
        return most_satisfied + total
        
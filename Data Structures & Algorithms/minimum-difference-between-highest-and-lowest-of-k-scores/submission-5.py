class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        
        nums.sort()
        L,R = 0,0
        count = 0
        res = []
        diff = float('inf')

        if len(nums) == 1:
            return 0

        for R in range(len(nums)):
            
            if R - L + 1 == k:
                diff = nums[R] - nums[L]
                L += 1

            res.append(diff)
        
        res.sort()
        return res[0]

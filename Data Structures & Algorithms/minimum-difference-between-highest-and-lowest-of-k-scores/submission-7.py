class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        
        nums.sort()
        L,R = 0,0
        count = 0
        curr = float('inf')
        diff = float('inf')

        for R in range(len(nums)):
            
            if R - L + 1 == k:
                curr = nums[R] - nums[L]
                L += 1

            diff = min(diff, curr)
        return diff

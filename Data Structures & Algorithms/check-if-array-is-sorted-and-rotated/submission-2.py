class Solution:
    def check(self, nums: List[int]) -> bool:
        original = nums.copy()
        h = {}

        for k,v in enumerate(nums):
            h[k] = v

        nums.sort()

        for k, v in h.items():
            if v == nums[0]:
                start = k 
                break

        arr = nums[-start:] + nums[:-start]
        print(arr)

        if arr == original:
            return True
        return False
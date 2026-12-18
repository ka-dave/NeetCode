class Solution:
    def check(self, nums: List[int]) -> bool:
        len_nums = len(nums)

        count = 0

        if len_nums == 1:
            return True

        for i in range(1, len_nums*2):
            if nums[(i-1) % len_nums] <= nums[i % len_nums]:
                count += 1
            else:
                count = 1
            
            if count == len_nums:
                return True

        return False



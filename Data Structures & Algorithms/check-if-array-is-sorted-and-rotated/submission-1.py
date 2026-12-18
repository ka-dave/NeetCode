class Solution:
    def check(self, nums: List[int]) -> bool:

# {0: 3, 1: 4, 2: 5, 3: 1, 4: 2}
# [1, 2, 3, 4, 5]

        arr2 = nums.copy()
        nums.sort()
        start = nums[-1]
        arr1 = nums

        for _ in range(len(arr1)):
            i = arr1[-1]
            arr1.pop()
            arr1.insert(0, i)

            if arr1 == arr2:
                return True
        return False
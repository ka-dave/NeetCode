class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        
        L,R = 0,0
        s = 0
        count = 0

        for R in range(len(arr)):
            s += arr[R]

            if R - L + 1 == k:
                if int(s/k) >= threshold:
                    count += 1

                s -= arr[L]
                L += 1
                
        return count


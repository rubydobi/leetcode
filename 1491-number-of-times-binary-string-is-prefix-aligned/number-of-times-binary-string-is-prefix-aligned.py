class Solution:
    def numTimesAllBlue(self, flips: list[int]) -> int:
        c = 0
        current_sum = 0
        
        for i in range(1, len(flips) + 1):
            current_sum += flips[i - 1]
            d = (i * (i + 1)) // 2
            
            if d == current_sum:
                c += 1
                
        return c

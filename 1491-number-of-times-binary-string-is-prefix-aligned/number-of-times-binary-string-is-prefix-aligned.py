class Solution:
    def numTimesAllBlue(self, flips: list[int]) -> int:
        mx = ans = 0
        for i, x in enumerate(flips, 1):
            if x > mx:
                mx = x
            if mx == i:
                ans += 1
        return ans

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0
        for i in range(len(nums)):
            ma = nums[i]
            mi = nums[i]
            for j in range(i, len(nums)):
                ma = max(ma, nums[j])
                mi = min(mi, nums[j])
                total += (ma - mi)
        return total

        
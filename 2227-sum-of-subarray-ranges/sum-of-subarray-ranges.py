class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def get_sum(is_max: bool) -> int:
            total = 0
            stack = []
            for i in range(len(nums) + 1):
                while stack and (i == len(nums) or (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i])):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += (i - mid) * (mid - left) * nums[mid]
                stack.append(i)
            return total

        return get_sum(True) - get_sum(False)

        
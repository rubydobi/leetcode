class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        p=1
        ans=[]
        z = nums.count(0)
        for i in nums:
            if i!=0:
                p*=i
        for v in nums:
            if z > 1:
                ans += [0]
            elif z == 1:
                if v==0:
                    ans += [p]

                else:
                    ans += [0]
            else:
                ans += [p // v]
        return ans

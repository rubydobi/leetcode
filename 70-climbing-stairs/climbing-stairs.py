class Solution:
    def climbStairs(self, n: int) -> int:
        i=1
        j=2
        ans=0
        if (n==1):
            return 1
        if (n==2):
            return 2

        for k in range(3,n+1):
            ans=i+j
            t=i+j
            i=j
            j=t
        return ans

            
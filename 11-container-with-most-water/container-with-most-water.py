class Solution:
    def maxArea(self, height: list[int]) -> int:
        i=0
        j=len(height)-1 
        w=j
        ans=0
        while (j>=i):
            if (ans<(w*min(height[i],height[j]))):
                ans=w*min(height[i],height[j])
                print(i ,j)
                print(ans)
            if (height[j]>height[i]):
                i+=1
            else:
                j-=1
            w-=1
        return ans

        
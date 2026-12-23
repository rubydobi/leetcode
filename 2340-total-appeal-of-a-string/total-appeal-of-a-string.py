class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        cur=ans=0
        last=[-1,]*26
        for i,c in enumerate(s):
            c=ord(c)-ord('a')
            cur+=i-last[c]
            ans+=cur
            last[c]=i
        return ans
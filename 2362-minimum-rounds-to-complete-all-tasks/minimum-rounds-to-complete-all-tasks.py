class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        freq = Counter(tasks)
        ans=0

        for j in freq.values():
            if (j==1):
                return -1
            ans+=((j+2)//3)
        return ans
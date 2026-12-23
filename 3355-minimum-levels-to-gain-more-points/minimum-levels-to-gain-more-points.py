class Solution:
    def minimumLevels(self, possible: List[int]) -> int:

        freq = (Counter(possible))
        
        score=0
        c0=0
        c1=0
        for i in range(len(possible)-1):
            if (possible[i]==0):
                score+=-1
                c0+=1
            if (possible[i]==1):
                score+=1
                c1+=1
            if score > (freq[1] - freq[0]) + (c0 - c1):
                return i+1
        return -1
        
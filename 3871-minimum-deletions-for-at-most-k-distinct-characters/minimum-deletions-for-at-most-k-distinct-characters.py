class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        freq =Counter(s).values()
        print (freq)
        v=sorted(freq,reverse=True)
        return len(s)-sum(v[:k])


        
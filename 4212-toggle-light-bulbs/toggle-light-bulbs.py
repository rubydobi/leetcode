class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        
        l=[]
        freq = Counter(bulbs)

        for i in freq:
            if (freq[i]%2!=0):
                l+=[i]
        l.sort()
        return l


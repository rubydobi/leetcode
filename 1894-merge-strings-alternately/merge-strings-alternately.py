class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1 = len(word1)
        l2 = len(word2)
        w = ''
        for i in range(min(l1,l2)):
            w += word1[i]+word2[i]
        if l1<l2:
            return w+word2[l1:]
        elif l1>l2:
            return w+word1[l2:]
        else:
            return w

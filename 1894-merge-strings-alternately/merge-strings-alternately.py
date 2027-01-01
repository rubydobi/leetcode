class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        a=""
        for i in range(0,min(len(word1),len(word2))):
            a+=word1[i]+word2[i]
        if len(word1)==len(word2):
            return a
        if len(word1)>len(word2):
            a+=word1[len(word2):len(word1)]
        else:
            a+=word2[len(word1):len(word2)]
        return a
        

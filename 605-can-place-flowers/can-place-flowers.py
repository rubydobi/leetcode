class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        s = "0"+ "".join(map(str, flowerbed))+"0" 
        
        while "000" in s:
            s = s.replace("000", "010", 1)
            
        return s.count("1") - sum(flowerbed) >= n
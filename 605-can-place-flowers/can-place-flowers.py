class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(0, len(flowerbed)):
            if n <= 0:
                return True

            if i == 0 and flowerbed[i] == 0:
                if len(flowerbed) == 1 or flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    n -= 1
            elif i == len(flowerbed)-1:
                if flowerbed[i] == 0 and flowerbed[i-1] == 0:
                    flowerbed[i] = 1
                    n -= 1
            else:
                if flowerbed[i] == 0 and flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    n -= 1

        
        
        if n <= 0:
            return True
        else:
            return False
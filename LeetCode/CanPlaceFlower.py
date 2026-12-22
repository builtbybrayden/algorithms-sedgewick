class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        addFlowers = 0

        for i in range(len(flowerbed)):
            if flowerbed[i] == 1:
                i += 2
            elif i == 0:
                if len(flowerbed) == 1:
                    addFlowers += 1
                    flowerbed[i] = 1
                    break
                elif flowerbed[i+1] == 0:
                    addFlowers += 1
                    flowerbed[i] = 1
                    i += 2
            elif i == len(flowerbed)-1 and flowerbed[i] == 0 and flowerbed[i-1] == 0:
                addFlowers += 1
                flowerbed[i] = 1
                i += 2
            elif flowerbed[i] == 0 and flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                addFlowers += 1
                flowerbed[i] = 1
                i += 2
            
        if n > addFlowers:
            return False
        else:
            return True

if __name__ == "__main__":
    import sys #Useage: python3 CanPlaceFlower.py 1 1 0 0 0 1 (n first, then flowerbed)
    
    n = int(sys.argv[1])
    flowerbed = [int(arg) for arg in sys.argv[2:]]
    obj = Solution().canPlaceFlowers(flowerbed, n)
    print(obj)
        
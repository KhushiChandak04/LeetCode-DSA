class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        if n == 0:
            return True #no flowers to plant, then its always true

        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:

                #check if left and right are empty or does not exist

                left = (i==0 or flowerbed[i-1] == 0)
                right = (i== len(flowerbed)-1 or flowerbed[i+1] ==0)

                if left and right:
                    flowerbed[i] =1 #plant flower
                    n -= 1 #decrease the no of flowers

                if n == 0: #all flowers planted
                    return True
        
        return False
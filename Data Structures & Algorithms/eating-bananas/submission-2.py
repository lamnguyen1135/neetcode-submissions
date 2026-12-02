class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        biggest = max(piles)
        r = biggest
        l = 1
        ans = biggest
        while l <= r:

            middle = int((l + r)/ 2)
            hours = h
            for i in range(len(piles)):
                hours -= piles[i] // middle
                if piles[i] % middle != 0:
                    hours -= 1
            if hours < 0:
                
                l = middle + 1
            else:
                ans = min(ans, middle)
                r = middle - 1


        return int(ans)




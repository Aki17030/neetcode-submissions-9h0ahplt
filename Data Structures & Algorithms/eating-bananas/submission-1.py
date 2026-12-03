class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #slowest speed
        left=1
        #right is max speed max(piles) because any more than that is meaning less
        right=max(piles)

        while left<=right:
            mid=left+(right-left)//2

            hours=0
            for pile in piles:
                hours+=math.ceil(pile/mid)
            if hours <=h:
                #too fast,decrese speed
                right=mid-1
            else:
                #too slow,increase speed
                left=mid+1
            
        return left




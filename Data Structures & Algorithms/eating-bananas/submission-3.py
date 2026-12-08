class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #slowest speed possible
        low=1        
        #fastest speed possible
        high=max(piles)
        while low<=high:
            mid=low+(high-low)//2
            # important part, now we will calculate the time taken if 
            # eaten at the speed at mid
            hours=0
            for pile in piles:
                hours+=math.ceil(pile/mid)
            if hours <= h:
                #why do we do "<=" it's because
                # are look for a solution that satisfies the conditon but it also 
                # means that there can be a smaller value ? 
                high=mid-1
            else:
                low=mid+1
        return low

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # #slowest speed
        # left=1
        # #right is max speed max(piles) because any more than that is meaning less
        # right=max(piles)

        # while left<=right:
        #     mid=left+(right-left)//2

        #     hours=0
        #     for pile in piles:
        #         hours+=math.ceil(pile/mid)
        #     if hours <=h:
        #         #too fast,decrese speed
        #         right=mid-1
        #     else:
        #         #too slow,increase speed
        #         left=mid+1
            
        # return left




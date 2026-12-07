class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low=max(weights)
        high=sum(weights)
        while low<=high:
            mid=low+(high-low)//2
            current_load=0
            days_required=1
            for weight in weights:
                if current_load+weight<=mid:
                    current_load+=weight
                else:
                    days_required+=1
                    current_load=weight
            if days_required <= days:
                high=mid-1
            else:
                low=mid+1
        return low
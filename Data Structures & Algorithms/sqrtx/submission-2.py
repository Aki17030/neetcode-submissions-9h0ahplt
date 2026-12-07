class Solution:
    def mySqrt(self, x: int) -> int:
        low=0
        high=x
        while low <= high:
            mid= low +(high - low)//2
            root = mid*mid
            if  root == x:
                return math.floor(mid)
            elif root < x:
                low=mid+1
            else:
                high=mid-1
            
        return low-1
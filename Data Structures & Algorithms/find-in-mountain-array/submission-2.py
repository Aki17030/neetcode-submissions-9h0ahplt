
class Solution:
    def peakInMountain(self,mountainArr: 'MountainArray'):
        l=0
        r=mountainArr.length()-1
        while l < r:
            mid = l + (r-l)//2
            if mountainArr.get(mid) < mountainArr.get(mid+1):
                l=mid+1
            else:
                r=mid    
        peak=l
        return peak
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        idx=self.peakInMountain(mountainArr)

        #first binary search from 0 to idx

        l=0
        r=idx

        while l <= r:
            mid =  l + (r-l)//2
            if mountainArr.get(mid)==target:
                return mid
            elif mountainArr.get(mid)<target:
                l=mid+1
            else:
                r=mid-1
        #============================# 
        #reverse binary search from idx + 1 to n - 1
        n = mountainArr.length()
        l = idx + 1
        r = n - 1
        
        while l <=r:
            mid = l + (r-l)//2
            if mountainArr.get(mid)==target:
                    return mid
            elif mountainArr.get(mid)<target:
                r=mid-1
            else:
                l=mid+1
        return -1
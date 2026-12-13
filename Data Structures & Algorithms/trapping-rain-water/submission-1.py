class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        lmx=[0]*n
        lmx[0]=height[0]
        for i in range(1,n):
            lmx[i]=max(lmx[i-1],height[i])
        rmx=[0]*n
        rmx[n-1]=height[n-1]
        for i in range(n-2,-1,-1):
            rmx[i]=max(rmx[i+1],height[i])
        total=0
        for i in range(n):
            num=min(rmx[i],lmx[i])-height[i]
            if num>=0:
                total+=num
        return total

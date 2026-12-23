class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        so heres what i understand.
        heights=[1,7,2,5,4,7,3,6]
        some sort of two pointer solution

        '''
        left=0
        right=len(heights)-1
        water=0
        while left < right:
            h=min(heights[left],heights[right])
            b=right-left
            area=h*b
            water=max(area,water)
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
        return water
    


































        # i=0
        # j=len(heights)-1
        # maxArea=0
        # while i<=j:
        #     h=min(heights[i],heights[j])
        #     w=j-i
        #     area=h*w
        #     maxArea=max(area,maxArea)
        #     if heights[i]>heights[j]:
        #         j-=1
        #     else:
        #         i+=1
        # return maxArea

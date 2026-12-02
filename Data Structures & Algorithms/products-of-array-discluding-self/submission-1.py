class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        #[1,1,1,1]
        prefix=1
        for i in range(n):
            result[i]=prefix
            prefix*=nums[i]
        # [1,1,2,]
        #[]
        suffix=1
        for i in range(n-1,-1,-1):

        # start n-1=3
        # stop = -1
        # step = -1
        #[3,2,1,0]
            
            result[i] *= suffix
            suffix *= nums[i]
        return result

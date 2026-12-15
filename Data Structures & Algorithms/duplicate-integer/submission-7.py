class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        s=set()
        for num in nums:
            s.add(num)

        if len(s)!=len(nums):
            return True
        else:
            return False
                
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # # s = set()
        # # for i in range(len(nums)):
        # #     s.add(nums[i])
        # # if len(s) == len(nums):
        # #     return False
        # # else:
        # #     return True
        # s = set()
        # for num in nums:
        #     s.add(num)

        # return len(s)!=len(nums)

class Solution:
    def twoSum(self,nums,target,start,result):
        left=start
        right=len(nums)-1
        while left < right:
            total=nums[left]+nums[right]
            if total < target:
                left+=1
            elif total > target:
                right-=1
            else:
                result.append([-target,nums[left],nums[right]])
                while left < right and nums[left]==nums[left+1]:
                    left+=1
                while left < right and nums[right]==nums[right-1]:
                    right-=1
                left+=1
                right-=1
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        if nums[i]+nums[j]+nums[k]===0
        return [[nums[i],nums[j],nums[k],[nums[i],nums[j],nums[k]]...
        '''
        '''
        really similar to twosum but with sorted array
        there we had to with a similar problem of having a sorted array.
        '''
        '''
        now why am I about a sorted array its because i have to sort this array to deal with duplicates
        once they are sorted what happens is that the duplicates align. 
        so we have a simple understanding,
        sort the array
        send it to two twoSum
        which will check if the two sum + third element is 0
        after which we add it to the result.
        
        '''
        if len(nums)<3:
            return []
        nums.sort()
        result=[]
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            
            #send it to two sum
            self.twoSum(nums,-nums[i],i+1,result)
        return result

        



































# class Solution:
#     def twoSum(self, nums, start, target, result):
#         left, right = start, len(nums) - 1

#         while left < right:
#             total = nums[left] + nums[right]

#             if total < target:
#                 left += 1
#             elif total > target:
#                 right -= 1
#             else:
#                 result.append([-target, nums[left], nums[right]])

#                 while left < right and nums[left] == nums[left + 1]:
#                     left += 1

#                 while left < right and nums[right] == nums[right - 1]:
#                     right -= 1

#                 left += 1
#                 right -= 1

#     def threeSum(self, nums: List[int]) -> List[List[int]]:
#         if len(nums) < 3:
#             return []

#         nums.sort()
#         result = []

#         for i in range(len(nums) - 2):
#             if i > 0 and nums[i] == nums[i - 1]:
#                 continue

#             self.twoSum(nums, i + 1, -nums[i], result)

#         return result




    # def twoSum(self,nums,start,target,result):
    #     left=start
    #     right=len(nums)-1
    #     while left < right:
    #         total =  nums[left] + nums[right]
    #         if total < target:
    #             left+=1
    #         elif total > target:
    #             right -=1
    #         else:
    #             result.append([-target,nums[left],nums[right]])
    #             while left < right and nums[left]==nums[left+1]:
    #                 left+=1
    #             while left <right and nums[right]==nums[right-1]:
    #                 right-=1
    #             left+=1
    #             right-=1




            # if len(nums)<3:
        #     return []
        # nums.sort()
        # result=[]
        # for i in range(len(nums)-2):
        #     if i>0 and nums[i]==nums[i-1]:
        #         continue

        #     self.twoSum(nums,i+1,-nums[i],result)
        # return result

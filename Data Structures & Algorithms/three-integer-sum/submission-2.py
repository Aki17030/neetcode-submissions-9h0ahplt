class Solution:
    def twoSum(self,nums,start,target,result):
        left=start
        right=len(nums)-1
        while left < right:
            total =  nums[left] + nums[right]
            if total < target:
                left+=1
            elif total > target:
                right -=1
            else:
                result.append([-target,nums[left],nums[right]])
                while left < right and nums[left]==nums[left+1]:
                    left+=1
                while left <right and nums[right]==nums[right-1]:
                    right-=1
                left+=1
                right-=1


    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums)<3:
            return []
        nums.sort()
        result=[]
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue

            self.twoSum(nums,i+1,-nums[i],result)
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
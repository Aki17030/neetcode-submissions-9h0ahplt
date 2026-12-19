class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        temp=[]
        result=[]
        nums.sort()
        def backtrack(index):
            result.append(temp.copy())
            for i in range(index,len(nums)):
                if i>index and nums[i]==nums[i-1]:
                    continue
                temp.append(nums[i])
                backtrack(i+1)
                temp.pop()
        backtrack(0)
        return result
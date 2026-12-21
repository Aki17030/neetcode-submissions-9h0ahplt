class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        # [2,4,1,3,5], k = 3
        # [1,2,3,4], k = 3
        # is it possible to divide them in such a  that they are equal. 
        k=4
        nums=matchsticks
        if sum(nums)%k!=0:
            return False
        target=sum(nums)//k
        nums.sort(reverse=True)
        #this instantly checks if the first element is not bigger than target. because if it is than it is not possible to form subsets. 
        if nums[0]>target:
            return False
            #this bucket will just store the sum of elem to check for if it is equal to target.
        buckets=[0]*k
        def backtrack(i):
            if i == len(nums):
                return True
            for j in range(k):
                if buckets[j]+nums[i] <= target:
                    buckets[j]+=nums[i]
                    if backtrack(i+1):
                        return True
                    buckets[j]-=nums[i]
                    if buckets[j]==0:
                        break
            return False
            
        return backtrack(0)



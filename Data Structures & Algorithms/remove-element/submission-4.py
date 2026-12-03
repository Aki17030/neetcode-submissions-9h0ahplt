class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # i = 0

        # for j in range(len(nums)):
        #     if nums[j] != val:
        #         nums[i] = nums[j]
        #         i += 1

        # return i

        slow=0
        for fast in range(len(nums)):
            if nums[fast]!=val:
                nums[slow]=nums[fast]
                slow+=1

        return slow
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i=0#creates a pointer in front of arr
        j=len(numbers)-1#creates a pointer in the back
        #now the idea is simple, we just start adding these.
        # if the sum is greater we move from right
        #if the sum is smaller we more from left
        #if the sum is equal we return the idx
        while i < j:
            #simply a while loop that runs until they dont cross each other.
            if numbers[i]+numbers[j]==target:
                return [i+1,j+1]
            elif numbers[i]+numbers[j]<target:
            #if the sum is smaller we more from left
                i+=1
            else:
            # if the sum is greater we move from right
                j-=1
        return []

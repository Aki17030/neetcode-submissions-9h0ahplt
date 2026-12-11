class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        i=0
        n=len(s)
        j=n-1
        for i in range((n//2)):
           s[i],s[j-i]=s[j-i],s[i] 
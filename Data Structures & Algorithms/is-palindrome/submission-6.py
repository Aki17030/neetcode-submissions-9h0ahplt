class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=""
        for letter in s:
            if letter.isalnum():
                cleaned+=letter.lower()
        n=len(cleaned)
        for i in range(n//2):
            if cleaned[i]!=cleaned[n-i-1]:
                return False
            else:
                continue
        return True
        
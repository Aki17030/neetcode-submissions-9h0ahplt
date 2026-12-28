class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        simple things i understand, 
        a str s of len(s) is given
        we have to find the longest substr without repeating chars. 
        we shall use two pointers to keep track of both ends of the window, 
        the right pointer will be traversing the array and if there is 
        somehting that is in the unique set, all we have to do is is simply add 
        
        the         
        char into the list and increase from the left. 
        '''
        left=0
        max_len=0
        st=set()
        for right in range(len(s)):
            while s[right] in st:
                st.remove(s[left])
                left+=1
            st.add(s[right])
            max_len=max(max_len,right-left+1)
        return max_len

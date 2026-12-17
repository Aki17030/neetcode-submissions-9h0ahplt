class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ans=0
        st=[]
        for token in tokens:
            if token=="+":
                temp1=st[-1]
                st.pop()
                temp2=st[-1]
                st.pop()
                st.append(temp1+temp2)
            elif token=="-":
                temp1=st[-1]
                st.pop()
                temp2=st[-1]
                st.pop()
                st.append(temp2-temp1)
            elif token=="*":
                temp1=st[-1]
                st.pop()
                temp2=st[-1]
                st.pop()
                st.append(temp1*temp2)
            elif token=="/":
                temp1=st[-1]
                st.pop()
                temp2=st[-1]
                st.pop()
                st.append(int(temp2/temp1))
            else:
                if token not in ["+","-","*","/"]:
                    st.append(int(token))
        return st[-1]
            

        
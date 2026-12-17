class MinStack:

    def __init__(self):
        self.st=[]
        self.min_stack=[]
    def push(self, val: int) -> None:
        if len(self.min_stack)==0:
            self.min_stack.append(val)
        else:
            self.min_stack.append(min(val,self.min_stack[-1]))
        self.st.append(val)
    def pop(self) -> None:
        self.st.pop()
        self.min_stack.pop()
    def top(self) -> int:
        return self.st[-1]
    def getMin(self) -> int:
        return self.min_stack[-1]

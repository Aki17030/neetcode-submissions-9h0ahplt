class MyQueue:
    def __init__(self):
        self.q1=[]
        self.q2=[]
    def push(self, x: int) -> None:
        self.q1.append(x)
    def pop(self) -> int:
        if not self.q2:
            while self.q1:
                self.q2.append(self.q1.pop())
        return self.q2.pop()#pop and returns it.
    def peek(self) -> int:
        #returns q1[0]
        if not self.q2:
            while self.q1:
                self.q2.append(self.q1.pop())
        return self.q2[-1]#only look.
    def empty(self) -> bool:
        return len(self.q1)==0 and len(self.q2)==0
# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
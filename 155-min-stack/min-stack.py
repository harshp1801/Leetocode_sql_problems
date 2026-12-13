class MinStack:

    def __init__(self):
        self.obj = []
        self.aux = []
        
    def push(self, value: int) -> None:
        self.obj.append(value)
        if not self.aux or value<=self.aux[-1]:
            self.aux.append(value)
        
    def pop(self) -> None:
        if self.obj[-1] == self.aux[-1]:
            self.aux.pop()   
        self.obj.pop()

    def top(self) -> int:
        return self.obj[-1]

    def getMin(self) -> int:
        return self.aux[-1]

# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
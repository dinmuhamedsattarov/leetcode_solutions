class MinStack(object):

    def __init__(self):
        self.l = []
        self.l1 = []
        

    def push(self, value):
        self.l.append(value)
        value = min(value, self.l1[-1] if self.l1 else value)
        self.l1.append(value)
        

    def pop(self):
        self.l.pop()
        self.l1.pop()
        

    def top(self):
        return self.l[-1]
        

    def getMin(self):
        return self.l1[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
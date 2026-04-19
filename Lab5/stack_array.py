# stack_array.py
# -------------------------------------------
# Stack implemented using an array (Python list)
# -------------------------------------------

class StackArray:
    def __init__(self, size=5):
        self.stack = []
        self.size = size
        self.top = -1

    def isEmpty(self):
        return self.top == -1

    def isFull(self):
        return len(self.stack) == self.size

    def push(self, data):
        if self.isFull():
            print("Stack Overflow!")
        else:
            self.stack.append(data)

    def pop(self):
        if self.isEmpty():
            print("Stack Underflow!")
            return None
        return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            return None
        return self.stack[-1]

class QueueArray:
    def __init__(self, size=5):
        self.queue = []
        self.size = size

    def isEmpty(self):
        return len(self.queue) == 0

    def isFull(self):
        return len(self.queue) == self.size

    def enqueue(self, data):
        if self.isFull():
            print("Queue Overflow!")
        else:
            self.queue.append(data)

    def dequeue(self):
        if self.isEmpty():
            print("Queue Underflow!")
            return None
        return self.queue.pop(0)

    def peek(self):
        return None if self.isEmpty() else self.queue[0]





from ArrayDeque import ArrayDeque
from ArrayStack import ArrayStack

class MidStack:
    def __init__(self):
        self.stack = ArrayStack()
        self.deque = ArrayDeque()

    def __len__(self):
        return len(self.stack) + len(self.deque)

    def is_empty(self):
        return self.stack.is_empty() and self.deque.is_empty()

    def push(self,val):
        self.deque.enqueue_last(val)
        if len(self.stack) < len(self.deque):
            self.stack.push(self.deque.dequeue_first())

    def top(self):
        if self.is_empty():
            raise Exception('MidStack is empty')
        if self.deque.is_empty():
            return self.stack.top()
        return self.deque.last()

    def pop(self):
        if self.is_empty():
            raise Exception('MidStack is empty')
        if len(self.stack) > len(self.deque):
            self.deque.enqueue_first(self.stack.pop())
        return self.deque.dequeue_last()

    def mid_push(self,val):
        if len(self.stack) > len(self.deque):
            self.deque.enqueue_first(val)
        else:
            self.stack.push(val)
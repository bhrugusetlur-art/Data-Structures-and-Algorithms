from ArrayStack import ArrayStack

class Queue:
    def __init__(self):
        self.stack1 = ArrayStack()
        self.stack2 = ArrayStack()

    def __len__(self):
        return len(self.stack1) + len(self.stack2)

    def is_empty(self):
        return len(self) == 0

    def enqueue(self, item):
        return self.stack1.push(item)

    def dequeue(self):
        if not self.is_empty():
            if self.stack2.is_empty():
                while len(self.stack1) != 0:
                    returned_val = self.stack1.pop()
                    self.stack2.push(returned_val)
                return self.stack2.pop()

            else:
                return self.stack2.pop()
        else:
            raise Exception('Queue is Empty')

    def first(self):
        if len(self) != 0:
            if self.stack2.is_empty():
                while not self.stack1.is_empty():
                    self.stack2.push(self.stack1.pop())
            return self.stack2.top()

        else:
            raise Exception('Queue is Empty')

# def main():
#     s = Queue_Alternative()
#     #print(s.dequeue())
#     s.enqueue(1)
#     s.enqueue(2)
#     s.enqueue(3)
#     s.enqueue(4)
#     s.enqueue(5)
#
#     print(s.dequeue())
#     print(s.top())
#     print(s.dequeue())
#     print(s.dequeue())
#
#     s.enqueue(6)
#     s.enqueue(7)
#
#     print(s.top())
#
# main()



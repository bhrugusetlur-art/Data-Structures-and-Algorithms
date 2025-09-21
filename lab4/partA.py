from dLL import DoublyLinkedList

class Stack1:
    def __init__(self):
        self.dLL = DoublyLinkedList()

    def __len__(self):
        return len(self.dLL)

    def is_empty(self):
        return len(self.dLL) == 0

    def push(self, elem):
        return self.dLL.add_last(elem)

    def pop(self):
        return self.dLL.delete_last()

    def top(self):
        return self.dLL.trailer.prev.data

    def __getitem__(self, i):
        if len(self.dLL) - i < i:
            tracer = self.dLL.trailer.prev
            for n in range(len(self) - i):
                tracer = tracer.prev

            return tracer

        else:
            tracer = self.dLL.header.next
            for n in range(i):
                tracer = tracer.next

            return tracer





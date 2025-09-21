class DoublyLinkedList:
    class Node:
        def __init__(self, elem=None, next=None, prev=None):
            self.data = elem
            self.next = next
            self.prev = prev

        def disconnect(self):
            self.data = None
            self.next = None
            self.prev = None

    def __init__(self):
        self.header = self.Node()
        self.trailer = self.Node()
        self.header.next = self.trailer
        self.trailer.prev = self.header
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return len(self) == 0

    def add_after(self, node, elem):
        newNode = self.Node(elem)

        predecessor = node
        successor = node.next

        predecessor.next = newNode
        successor.prev = newNode

        newNode.prev = predecessor
        newNode.next = successor

        self.size += 1
        return newNode

    def add_first(self, elem):
        return self.add_after(self.header, elem)

    def add_last(self, elem):
        return self.add_after(self.trailer.prev, elem)

    def add_before(self, node, elem):
        return self.add_after(node.prev, elem)

    def delete_node(self, node):
        if (self.is_empty()):
            raise Exception("LinkedList is Empty!!!")
        predecessor = node.prev
        successor = node.next

        returned_item = node.data
        node.disconnect()

        predecessor.next = successor
        successor.prev = predecessor
        self.size -= 1

        return returned_item

    def delete_first(self):
        return self.delete_node(self.header.next)

    def delete_last(self):
        return self.delete_node(self.trailer.prev)

    def __getitem__(self, i):
        if i >= self.size or i < 0:
            raise Exception('Index Error')
        if (len(self) - i) < i:
            tracer = self.trailer.prev
            for n in range(len(self) - i + 1):
                tracer = tracer.prev

            return tracer

        else:
            tracer = self.header.next
            for n in range(i):
                tracer = tracer.next

            return tracer

    def __iter__(self):
        cursor = self.header.next
        while cursor is not self.trailer:
            yield cursor.data
            cursor = cursor.next

    def __repr__(self):
        # [100 <---> 200 <---> 500]
        return "[" + " <---> ".join([str(each) for each in self]) + "]"


def reverse_by_nodes(double_linked):
    tracer = double_linked.header
    for i in range(double_linked.size):
        item = double_linked.delete_last()
        double_linked.add_after(tracer, item)
        tracer = tracer.next


def reverse_dLL_by_data(double_linked):
    lst = [val for val in double_linked]
    mid = len(lst) // 2
    for i in range(mid):
        lst[i], lst[-(i + 1)] = lst[-(i + 1)], lst[i]

    tracer = double_linked.header.next
    while tracer != double_linked.trailer:
        tracer.data = lst[0]
        tracer = tracer.next
        lst.pop(0)

dLL = DoublyLinkedList()
dLL.add_first(0)
dLL.add_first(1)
dLL.add_first(2)
dLL.add_first(3)
dLL.add_first(4)
dLL.add_first(5)
dLL.add_first(6)
dLL.add_first(7)
dLL.add_first(8)
dLL.add_first(9)

print(dLL[3].data)
for val in dLL:
    print(val, end = ' ')

reverse_dLL_by_data(dLL)

for val in dLL:
    print(val, end = ' ')

reverse_by_nodes(dLL)

for val in dLL:
    print(val, end = ' ')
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

    def __iter__(self):
        cursor = self.header.next
        while cursor is not self.trailer:
            yield cursor.data
            cursor = cursor.next

    def __repr__(self):
        # [100 <---> 200 <---> 500]
        return "[" + " <---> ".join([str(each) for each in self]) + "]"



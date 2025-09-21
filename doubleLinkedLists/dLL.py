class DoublyLinkedList:

    class Node:
        def __init__(self, elem = None, next = None, prev = None):
            self.data = elem
            self.next = next
            self.prev = prev

            #pass
        def disconnect(self):
            self.data = None
            self.next = None
            self.prev = None

            #pass

    def __init__(self):
        self.header = self.Node()
        self.trailer = self.Node()
        self.header.next = self.trailer
        self.trailer.prev = self.header
        self.size = 0
        #pass

    def __len__(self):
        return self.size

        #pass

    def is_empty(self):
        return len(self) == 0

        #pass

    def add_after(self, node, elem): # theta(1)
        newNode = self.Node(elem)

        predecessor = node
        successor = node.next

        predecessor.next = newNode
        successor.prev = newNode

        newNode.prev = predecessor
        newNode.next = successor

        self.size += 1
        return newNode

    def add_first(self, elem): # theta(1)
        return self.add_after(self.header, elem)

    def add_last(self, elem): # theta(1)
        return self.add_after(self.trailer.prev, elem)
        #pass

    def add_before(self, node, elem): # theta(1)
        return self.add_after(node.prev, elem)
        #pass

    def delete_node(self, node): #theta(1)
        if(self.is_empty()):
            raise Exception("LinkedList is Empty!!!")
        predecessor = node.prev
        successor = node.next

        returned_item = node.data
        node.data = node.next = node.prev = None

        predecessor.next = successor
        successor.prev = predecessor
        self.size -= 1

        return returned_item

        #pass

    def delete_first(self): #theta(1)
        return self.delete_node(self.header.next)
        #pass


    def delete_last(self): #theta(1)
        return self.delete_node(self.trailer.prev)
        #pass

    def last(self):
        return self.trailer.prev


    def __iter__(self): # for each in DLL: print(each)
        cursor = self.header.next
        while cursor is not self.trailer:
            yield cursor.data
            cursor = cursor.next

        #pass

    def __repr__(self):
        #[100 <---> 200 <---> 500]
        return "["+ " <---> ".join([str(each) for each in self])+"]"




def remove_all(dLL, target):
    cursor = dLL.header.next
    while cursor is not dLL.trailer:
        if cursor.data == target:
            next_node = cursor.next
            dLL.delete_node(cursor)
            cursor = next_node
        else:
            cursor = cursor.next
    pass


# =============================================================================
#
#
dll = DoublyLinkedList()
node_1 = dll.add_first(100)
node_2 = dll.add_after(node_1,200)
node_3 = dll.add_last(500)
node_4 = dll.add_after(node_3,200)
node_5 = dll.add_last(100)
node_3 = dll.add_last(500)
#
#
print(dll)
#
# remove_all(dll, 100)
#
# print(dll)
#
#
# =============================================================================


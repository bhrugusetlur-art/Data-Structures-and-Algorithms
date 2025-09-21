from dLL import DoublyLinkedList

def rotate_dll(dll, n):
    tracer = dll.trailer

    for i in range(n):
        tracer = tracer.prev

    dll.trailer.prev.next = dll.header.next
    dll.header.next = tracer
    tracer.prev.next = dll.trailer

def is_palindrome(dll):
    def helper(tracer1, tracer2):
        if tracer1 == tracer2:
            return True

        else:
            if tracer1.data == tracer2.data:
                return helper(tracer1.next, tracer2.prev)

            else:
                return False

    tracer1, tracer2 = dll.header.next, dll.trailer.prev
    return helper(tracer1, tracer2)


def partition_dll(dll, n):
    def helper(tracer1, tracer2, n):
        if tracer1 == tracer2:
            return

        if tracer1.next == tracer2:
            if tracer1.data >= n > tracer2.data:
                tracer1.data, tracer2.data = tracer2.data, tracer1.data
                return
            else:
                return
        if tracer1.data < n <= tracer2.data:
            return helper(tracer1.next, tracer2.prev, n)

        elif tracer1.data >= n and tracer2.data >= n:
            return helper(tracer1, tracer2.prev, n)

        elif tracer1.data < n and tracer2.data < n:
            return helper(tracer1.next, tracer2, n)

        else:
            tracer1.data, tracer2.data = tracer2.data, tracer1.data
            return helper(tracer1.next, tracer2.prev, n)

    tracer1 = dll.header.next
    tracer2 = dll.trailer.prev

    helper(tracer1, tracer2, n)

def swap_node_pairs(dll):
    node1 = dll.header.next
    if len(dll) % 2 == 0:
        while node1.next is not None:
            node2 = node1.next
            node1.prev.next, node2.next.prev = node2, node1
            node1.next, node2.prev = node2.next, node1.prev
            node1.prev, node2.next = node2, node1

            node1 = node1.next
    else:
        while node1.next is not dll.trailer:
            node2 = node1.next
            node1.prev.next, node2.next.prev = node2, node1
            node1.next, node2.prev = node2.next, node1.prev
            node1.prev, node2.next = node2, node1

            node1 = node1.next

def merge_sorted_lists(s1, s2):
    def helper(tracer1, tracer2, result):
        if tracer1 is s1.trailer and tracer2 is s2.trailer:
            return result

        if tracer1 is s1.trailer and tracer2:
            while tracer2 is not s2.trailer:
                result.add_last(tracer2.data)
                tracer2 = tracer2.next
            return result

        if tracer2 is s2.trailer and tracer1:
            while tracer1 is not s1.trailer:
                result.add_last(tracer1.data)
                tracer1 = tracer1.next
            return result

        if tracer1.data < tracer2.data:
            result.add_last(tracer1.data)
            return helper(tracer1.next, tracer2, result)

        if tracer2.data < tracer1.data:
            result.add_last(tracer2.data)
            return helper(tracer1, tracer2.next, result)

    r = DoublyLinkedList()
    t1 = s1.header.next
    t2 = s2.header.next

    return helper(t1, t2, r)

def switch_heads(dll1, dll2):
    dll1.header.next, dll2.header.next = dll2.header.next, dll1.header.next
    dll1.header.next.next, dll2.header.next.next = dll2.header.next.next, dll1.header.next.next
    dll1.header.next.prev, dll2.header.next.prev = dll1.header, dll2.header
    dll1.header.next.next.prev, dll2.header.next.next.prev = dll1.header.next, dll2.header.next

def main():
    dll1 = DoublyLinkedList()
    dll2 = DoublyLinkedList()
    dll1.add_last(1)
    dll1.add_last(2)
    dll1.add_last(3)
    dll1.add_last(7)
    dll1.add_last(9)

    dll2.add_last(4)
    dll2.add_last(5)
    dll2.add_last(6)
    dll2.add_last(8)

    print(dll1)
    print(dll2)





    swap_node_pairs(dll1)
    print(dll1)
main()


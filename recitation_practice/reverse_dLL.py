from dLL import DoublyLinkedList

# def reverse_dLL(dLL):
#     node1 = dLL.header.next
#     tracer = dLL.header
#     tracer2 = dLL.trailer.prev
#     while node1.next is not dLL.trailer:
#         tracer.next = tracer2
#         tracer.prev = tracer
#         tracer = tracer2
#         tracer2 = tracer2.prev
#         if tracer2 == node1:
#             tracer2.next = dLL.trailer
#             dLL.trailer.prev = tracer2
#
#
#
#     return dLL

def reverse_dll(dll):
    tracer = dll.header

    while tracer is not None:
        tracer.next, tracer.prev = tracer.prev, tracer.next
        tracer = tracer.prev

    dll.header, dll.trailer = dll.trailer, dll.header

    return dll

dLL = DoublyLinkedList()
dLL.add_last(1)
dLL.add_last(2)
dLL.add_last(3)
dLL.add_last(4)
dLL.add_last(5)

print(dLL)

reverse_dll(dLL)
print(dLL)


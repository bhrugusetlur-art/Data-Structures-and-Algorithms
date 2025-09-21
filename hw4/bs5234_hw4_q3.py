from DoublyLinkedList import DoublyLinkedList

def merge_linked_lists(lnk_lst1, lnk_lst2):
    result = DoublyLinkedList()

    def merge_helper(node1, node2):
        if node1 is lnk_lst1.trailer and node2 is lnk_lst2.trailer:
            return result

        if node1 is lnk_lst1.trailer:
            tracer = node2
            while tracer is not lnk_lst2.trailer:
                result.add_last(tracer.data)
                tracer = tracer.next
            return result

        if node2 is lnk_lst2.trailer:
            tracer = node1
            while tracer is not lnk_lst1.trailer:
                result.add_last(tracer.data)
                tracer = tracer.next
            return result

        if node1.data < node2.data:
            result.add_last(node1.data)
            return merge_helper(node1.next, node2)

        else:
            result.add_last(node2.data)
            return merge_helper(node1, node2.next)

    merge_helper(lnk_lst1.header.next, lnk_lst2.header.next)
    return result






# dll1 = DoublyLinkedList()
# dll2 = DoublyLinkedList()
#
# dll1.add_last(1)
# dll1.add_last(3)
# dll1.add_last(5)
# dll1.add_last(17)
# dll1.add_last(19)
#
# dll2.add_last(2)
# dll2.add_last(10)
# dll2.add_last(16)
# dll2.add_last(18)
# dll2.add_last(20)
#
# x = merge_linked_lists(dll1, dll2)
#
# print(x)
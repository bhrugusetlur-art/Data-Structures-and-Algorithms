from DoublyLinkedList import DoublyLinkedList

def copy_linked_list(lnk_lst):
    tracer = lnk_lst.header.next
    new_lst = DoublyLinkedList()
    while tracer is not lnk_lst.trailer:
        new_lst.add_last(tracer.data)
        tracer = tracer.next

    return new_lst


def deep_copy_linked_list(lnk_lst):
    trace = lnk_lst.header.next
    new_lst = DoublyLinkedList()

    def helper(tracer, sub_lst):
        if tracer.data is None:
            return None

        else:
            if isinstance(tracer.data, int):
                sub_lst.add_last(tracer.data)


            else:
                sub_lst1 = DoublyLinkedList()
                sub_lst.add_last(sub_lst1)
                new_tracer = tracer.data.header.next

                helper(new_tracer, sub_lst1)

            return helper(tracer.next, sub_lst)

    helper(trace, new_lst)

    return new_lst



# def main():
#     # Level 1: innermost list
#     level1 = DoublyLinkedList()
#     level1.add_last(10)
#     level1.add_last(20)
#
#     # Level 2: middle list containing level1 and an integer
#     level2 = DoublyLinkedList()
#     level2.add_last(level1)
#     level2.add_last(30)
#
#     # Level 3: outermost list containing level2 and another integer
#     level3 = DoublyLinkedList()
#     level3.add_last(level2)
#     level3.add_last(40)
#
#
#
#
#
#
#     print(level3)
#
#     print(deep_copy_linked_list(level3))
#
#
# main()


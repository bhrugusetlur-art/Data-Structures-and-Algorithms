def lowestCommonAncestor(root, p, q):
    if root is None:
        return None

    if p < root.data and q < root.data:
        return lowestCommonAncestor(root.left, p, q)

    elif p > root.data > root.data:
        return lowestCommonAncestor(root.right, p, q)

    else:
        return root



def two_sum(nums, target):
    table = {}

    for i in range(len(nums)):
        complement = target - i

    try:
        return table[complement]


class Reservation_lst:
    def __init__(self):
        self.lst = DoublyLinkedList()
        self.size = 0
        self.parties = {}

    def add_party(self, party_name, party_size):
        self.parties[party_name] = party_size
        self.lst.add_last(party_name)
        self.size += self.parties[party_name]





    def add_to_party(self, party, new_guests):
        self.parties[party] += new_guests

    def cancel_reservation






def splice(l1, l2, index):
    if index > l1.size:
        raise IndexError('Index out of bounds')
    tracer = l1.header.next
    count = 0
    while tracer is not l1.trailer:
        if count == index:
            tracer2 = l2.header.next
            tracer = tracer.prev
            while tracer2 is not l2.trailer:
                l1.add_after(tracer, tracer2.data)
                tracer = tracer.next
                tracer2 = tracer2.next

        else:
            tracer = tracer.next
            count += 1

    return l1





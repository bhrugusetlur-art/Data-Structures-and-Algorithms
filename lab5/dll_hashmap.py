from dLL import DoublyLinkedList

class ReservationList:
    def __init__(self):
        self.rl = DoublyLinkedList()
        self.parties = {}

    def add_party(self, party_name, num_guests):
        if party_name not in self.parties:
            node = self.rl.add_last((party_name, num_guests))
            self.parties[party_name] = node

        else:
            node = self.parties[party_name]
            name, number = node.data
            node.data = (name, num_guests)

    def delete_party(self, party_name):
        if party_name not in self.parties:
            raise Exception('Party not found')

        node = self.parties[party_name]
        self.rl.delete_node(node)
        del(self.parties[party_name])

    def add_party_after(self, ref_party, party_name):
        ref_node = self.parties[ref_party]
        node = self.parties[party_name]
        node_val = node.data
        self.rl.delete_node(node)
        new_node = self.rl.add_after(ref_node, node_val)
        self.parties[party_name] = new_node

    def get_first_party(self):
        return self.rl.header.next.data


def main():
    r = ReservationList()
    r.add_party('John', 3)
    r.add_party('Raymond', 5)
    r.add_party('Francis', 4)
    r.add_party('Claire', 6)
    print(r.get_first_party())
    r.add_party('John', 7)
    r.add_party_after('John', 'Claire')
    print(r.get_first_party())
    r.delete_party('John')
    print(r.get_first_party())
main()
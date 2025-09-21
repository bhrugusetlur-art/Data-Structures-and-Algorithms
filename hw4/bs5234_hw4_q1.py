from DoublyLinkedList import DoublyLinkedList

class CompactString:
    def __init__(self, orig_str):
        self.data = DoublyLinkedList()
        if not orig_str:
            return

        current_char = orig_str[0]
        count = 1
        for i in range(1, len(orig_str)):
            if orig_str[i] == current_char:
                count += 1
            else:
                self.data.add_last((current_char, count))
                current_char = orig_str[i]
                count = 1
        self.data.add_last((current_char, count))

    def __add__(self, other):
        new_compact_str = CompactString('')

        # copy self runs
        node = self.data.header.next
        while node is not self.data.trailer:
            ch, cnt = node.data
            new_compact_str.data.add_last((ch, cnt))
            node = node.next

        if other.data.is_empty():
            return new_compact_str

        if new_compact_str.data.is_empty():
            node = other.data.header.next
            while node is not other.data.trailer:
                ch, cnt = node.data
                new_compact_str.data.add_last((ch, cnt))
                node = node.next
            return new_compact_str

        last_new = new_compact_str.data.trailer.prev
        first_other = other.data.header.next
        last_ch, last_cnt = last_new.data
        first_ch, first_cnt = first_other.data

        if last_ch == first_ch:
            last_new.data = (last_ch, last_cnt + first_cnt)
            node = first_other.next
        else:
            node = first_other

        while node is not other.data.trailer:
            ch, cnt = node.data
            new_compact_str.data.add_last((ch, cnt))
            node = node.next

        return new_compact_str

    def __lt__(self, other):
        return self._compare(other) < 0

    def __le__(self, other):
        return self._compare(other) <= 0

    def __gt__(self, other):
        return self._compare(other) > 0

    def __ge__(self, other):
        return self._compare(other) >= 0

    def _compare(self, other):
        a = self.data.header.next
        b = other.data.header.next

        if a is self.data.trailer and b is other.data.trailer:
            return 0
        if a is self.data.trailer:
            return -1
        if b is other.data.trailer:
            return 1

        a_ch, a_cnt = a.data
        b_ch, b_cnt = b.data

        while True:
            if a_ch < b_ch:
                return -1
            if a_ch > b_ch:
                return 1

            use = a_cnt if a_cnt < b_cnt else b_cnt
            a_cnt -= use
            b_cnt -= use

            if a_cnt == 0:
                a = a.next
                if a is self.data.trailer:
                    if b_cnt > 0:
                        return -1
                    b = b.next
                    if b is other.data.trailer:
                        return 0
                    b_ch, b_cnt = b.data
                    return -1
                a_ch, a_cnt = a.data

            if b_cnt == 0:
                b = b.next
                if b is other.data.trailer:
                    if a_cnt > 0:
                        return 1
                    a = a.next
                    if a is self.data.trailer:
                        return 0
                    a_ch, a_cnt = a.data
                    return 1
                b_ch, b_cnt = b.data

    def __repr__(self):
        result = []
        node = self.data.header.next
        while node is not self.data.trailer:
            ch, cnt = node.data
            result.append(ch * cnt)
            node = node.next
        return "".join(result)

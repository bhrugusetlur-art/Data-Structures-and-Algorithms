from BinarySearchTreeMap import BinarySearchTreeMap

def successor(bst, key):
    def find_key(tracer):
        if tracer.item.key == key:
            return tracer

        if key < tracer.item.key:
            return find_key(tracer.left)

        if key > tracer.item.key:
            return find_key(tracer.right)

    cursor = find_key(bst.root)

    if cursor.right is not None:
        cursor = cursor.right
        while cursor.left is not None:
            cursor = cursor.left
        return cursor.item.key

    else:
        if cursor.parent.left == cursor:
            return cursor.parent.item.key

        else:
            while cursor.parent.left != cursor:
                cursor = cursor.parent
            return cursor.parent.item.key


def predecessor(bst, key):
    def find_key(tracer):
        if tracer.item.key == key:
            return tracer

        if key < tracer.item.key:
            return find_key(tracer.left)

        if key > tracer.item.key:
            return find_key(tracer.right)

    cursor = find_key(bst.root)

    




def main():
    bst = BinarySearchTreeMap()
    for k in [15, 10, 20, 8, 12, 17, 25, 11]:
        bst.insert(k)
    print("succ(12):", successor(bst, 25))     # (15, None)
    print("pred(12):", predecessor(bst, 12))   # (11, None)
    # print("succ(25):", bst.successor(25))     # None
    # print("pred(8):",  bst.predecessor(8))    # None

if __name__ == "__main__":
    main()

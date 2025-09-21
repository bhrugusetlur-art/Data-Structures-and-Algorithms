from BinarySearchTreeMap import BinarySearchTreeMap

def min_max_BST(bst):
    start = bst.root
    while start.left is not None:
        start = start.left

    low = start.item.key

    start = bst.root
    while start.right is not None:
        start = start.right

    high = start.item.key

    return low, high


def glt_n(bst, n):
    if n < min_max_BST(bst)[0]:
        return -1

    start = bst.root
    tracker = None
    while start is not None:
        if n < start.item.key:
            tracker = start
            start = start.left

        elif n > start.item.key:
            tracker = start
            start = start.right

        else:
            return start.item.key

    if tracker.item.key < n:
        return tracker.item.key

    while tracker is not tracker.parent.right:
        tracker = tracker.parent

    return tracker.parent.item.key



def main():
    bst = BinarySearchTreeMap()

    # Insert nodes in the order to match the structure from the diagram
    for key in [5, 2, 1, 3, 12, 9, 21, 19, 25]:
        bst[key] = None

    # Test cases
    test_vals = [21, 85, 25]
    for val in test_vals:
        print(f"Input: n = {val}")
        print(f"Output: {glt_n(bst, val)}\n")

    print(min_max_BST(bst))
main()
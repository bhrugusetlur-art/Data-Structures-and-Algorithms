from BinarySearchTreeMap import BinarySearchTreeMap
from dLL import DoublyLinkedList

def preorder_traversal(bst):
    result = DoublyLinkedList()

    start = bst.root

    def helper(start):
        if start is None:
            return None

        result.add_last(start.item.key)
        helper(start.left)
        helper(start.right)


    helper(start)

    return result

def postorder_traversal(bst):
    result = DoublyLinkedList()

    start = bst.root

    def helper(start):
        if start is None:
            return None

        helper(start.left)
        helper(start.right)
        result.add_last(start.item.key)

    helper(start)

    return result

def inorder_traversal(bst):
    result = DoublyLinkedList()

    start = bst.root

    def helper(start):
        if start is None:
            return None

        helper(start.left)
        result.add_last(start.item.key)
        helper(start.right)

    helper(start)

    return result


def height_bst(bst):
    start = bst.root

    def helper(root):
        if root is None:
            return -1

        return 1 + max(helper(root.left), helper(root.right))


    return helper(start)

def preorder_iterative(bst):
    root = bst.root
    lst = []
    lst.append(root)
    while len(lst) != 0:
        returned_val = lst.pop()
        print(returned_val.item.key, end = ' ')
        if returned_val.right:
            lst.append(returned_val.right)
        if returned_val.left:
            lst.append(returned_val.left)

    print()


def main():
    bst = BinarySearchTreeMap()
    for k in [50, 30, 70, 20, 40, 60, 80]:
        bst.insert(k, str(k))

    preorder_iterative(bst)
    print(preorder_traversal(bst))



main()
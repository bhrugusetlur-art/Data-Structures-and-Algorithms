from linkedBinaryTrees import LinkedBinaryTree

def even_sum_linked_binary_tree(root):
    if root is None:
        return 0
    else:
        left = even_sum_linked_binary_tree(root.left)
        right = even_sum_linked_binary_tree(root.right)
        return root.data + left + right if root.data % 2 == 0 else left + right

def is_full_tree(root):
    if root is None:
        return True

    if root.left is None and root.right is None:
        return True

    if root.left is not None and root.right is not None:
        return is_full_tree(root.left) and is_full_tree(root.right)

    return False

a = LinkedBinaryTree.Node(5)
b = LinkedBinaryTree.Node(4)
c = LinkedBinaryTree.Node(6, a, b)
d = LinkedBinaryTree.Node(8)
e = LinkedBinaryTree.Node(10, None, d)
f = LinkedBinaryTree.Node(12, e, c)

print(even_sum_linked_binary_tree(f))
print(4 in f)
print(is_full_tree(f))




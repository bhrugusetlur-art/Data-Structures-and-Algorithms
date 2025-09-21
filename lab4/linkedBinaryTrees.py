class LinkedBinaryTree:
    class Node:
        def __init__(self, data = None, left = None, right = None, parent = None):
            self.data = data
            self.left = left
            if self.left is not None:
                self.left.parent = self
            self.right = right
            if self.right is not None:
                self.right.parent = self
            self.parent = parent


    def __init__(self, root = None):
        self.root = root
        self.size = self.count_nodes()

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0

    def count_nodes(self):
        def subtree_count_nodes(node):
            if node is None:
                return 0
            return 1 + subtree_count_nodes(node.left) + subtree_count_nodes(node.right)

        return subtree_count_nodes(self.root)

    def __contains__(self, item):
        def helper(node, val):
            if node is None:
                return False
            if node.data == val:
                return True
            return helper(node.left, val) or helper(node.right, val)

        return helper(self.root, item)


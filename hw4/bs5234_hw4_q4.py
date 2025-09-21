from LinkedBinaryTree import LinkedBinaryTree

def min_and_max(bin_tree):
    if bin_tree.is_empty():
        raise Exception('Tree is empty')



    def subtree_min_max(node):
        if node is None:
            return float('inf'), float('-inf')

        left_min, left_max = subtree_min_max(node.left)
        right_min, right_max = subtree_min_max(node.right)

        current_min = min(node.data, left_min, right_min)
        current_max = max(node.data, left_max, right_max)

        return current_min, current_max

    return subtree_min_max(bin_tree.root)






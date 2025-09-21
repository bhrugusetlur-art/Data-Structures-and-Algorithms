class BinarySearchTreeMap:
    class Item:
        def __init__(self, key, value=None):
            self.key = key
            self.value = value

    class Node:
        def __init__(self, item):
            self.item = item
            self.parent = None
            self.left = None
            self.right = None

        def num_children(self):
            count = 0
            if (self.left is not None):
                count += 1
            if (self.right is not None):
                count += 1
            return count

        def disconnect(self):
            self.item = None
            self.parent = None
            self.left = None
            self.right = None

    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return len(self) == 0

    def __getitem__(self, key):  # d[k]
        node = self.find_node(key)

        if node is not None:
            return node.item.value
        else:
            raise KeyError(str(key) + " not found!!!")

    def find_node(self, key):
        currNode = self.root

        while currNode is not None:
            if currNode.item.key == key:
                return currNode
            elif key < currNode.item.key:
                currNode = currNode.left
            else:
                currNode = currNode.right

        return None

    def __setitem__(self, key, value=None):  # d[k] = value
        node = self.find_node(key)

        if node is not None:
            node.item.value = value
        else:
            self.insert(key, value)

    def insert(self, key, value=None):
        item = BinarySearchTreeMap.Item(key, value)
        new_node = BinarySearchTreeMap.Node(item)

        if (self.is_empty()):
            self.root = new_node
            self.size = 1
        else:
            parent = self.root

            if key < parent.item.key:
                currNode = parent.left
            else:
                currNode = parent.right

            while currNode is not None:
                parent = currNode

                if key < parent.item.key:
                    currNode = parent.left
                else:
                    currNode = parent.right

            if key < parent.item.key:
                parent.left = new_node
            else:
                parent.right = new_node

            new_node.parent = parent
            self.size += 1

    def __delitem__(self, key):
        node = self.find_node(key)
        if node is None:
            raise KeyError(str(key) + " not found!!!")
        else:
            self.delete_node(node)

    def delete_node(self, node_to_delete):
        item = node_to_delete.item
        num_of_children = node_to_delete.num_children()

        if node_to_delete is self.root:
            if (num_of_children == 0):
                self.root = None
                self.size = 0
                node_to_delete.disconnect()
            elif (num_of_children == 1):
                if self.root.left is not None:
                    self.root = self.root.left
                else:
                    self.root = self.root.right

                self.root.parent = None
                self.size -= 1
                node_to_delete.disconnect()
            else:
                max_left_predecessor = self.subtree_max(node_to_delete.left)
                node_to_delete.item = max_left_predecessor.item
                self.delete_node(max_left_predecessor)

        else:
            if (num_of_children == 0):
                parent = node_to_delete.parent

                if node_to_delete is parent.left:
                    parent.left = None
                else:
                    parent.right = None

                self.size -= 1
                node_to_delete.disconnect()

            elif (num_of_children == 1):
                parent = node_to_delete.parent

                if node_to_delete.left is not None:
                    child = node_to_delete.left
                else:
                    child = node_to_delete.right

                if node_to_delete is parent.left:
                    parent.left = child
                else:
                    parent.right = child

                child.parent = parent
                self.size -= 1
                node_to_delete.disconnect()
            else:
                max_left_predecessor = self.subtree_max(node_to_delete.left)
                node_to_delete.item = max_left_predecessor.item
                self.delete_node(max_left_predecessor)

            return item

    def inorder(self):
        def subtree_inorder(root):
            if (root is None):
                pass
            else:
                yield from subtree_inorder(root.left)
                yield root
                yield from subtree_inorder(root.right)

    def __iter__(self):
        for node in self.inorder():
            yield node.item.key


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    # Height of the node
    def get_height(self, node):
        if not node:
            return 0
        return node.height

    # Balance factor
    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    # Right rotation
    def right_rotate(self, y):
        x = y.left
        T2 = x.right


        x.right = y
        y.left = T2

        # calculate heights
        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        x.height = 1 + max(
            self.get_height(x.left),
            self.get_height(x.right)
        )

        return x

    # Left rotation
    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        # Calculate heights
        x.height = 1 + max(
            self.get_height(x.left),
            self.get_height(x.right)
        )

        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        return y

    # Insert
    def insert(self, root, value):

        # Normal BST insertion
        if not root:
            return Node(value)

        if value < root.value:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)

        # Update height
        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right)
        )

        # Balance factor
        balance = self.get_balance(root)

        # LEFT LEFT
        if balance > 1 and value < root.left.value:
            return self.right_rotate(root)

        # RIGHT RIGHT
        if balance < -1 and value > root.right.value:
            return self.left_rotate(root)

        # LEFT RIGHT
        if balance > 1 and value > root.left.value:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RIGHT LEFT
        if balance < -1 and value < root.right.value:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Inorder traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.value, end=" ")
            self.inorder(root.right)

from bst import BinarySearchTree
from avl import AVLTree


def find_min(root):

    if root is None:
        return None

    current = root

    while current.left:
        current = current.left

    return current.value


# BST
bst = BinarySearchTree()

bst.insert(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)
bst.insert(40)

print("BST minimum:", find_min(bst.root))


# AVL
avl = AVLTree()
root = None

values = [10, 20, 30, 40, 50, 25]

for v in values:
    root = avl.insert(root, v)

print("AVL minimum:", find_min(root))
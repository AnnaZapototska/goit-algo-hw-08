from bst import BinarySearchTree
from avl import AVLTree

def find_sum(root):
    
    if root is None:
        return 0

    return (
        root.value +
        find_sum(root.left) +
        find_sum(root.right)
    )


# BST

bst = BinarySearchTree()

bst.insert(50)
bst.insert(30)
bst.insert(70)
bst.insert(20)
bst.insert(40)

print("BST sum:", find_sum(bst.root))

# AVL
avl = AVLTree()
root = None

values = [10, 20, 30, 40, 50, 25]

for v in values:
    root = avl.insert(root, v)

print("AVL sum:", find_sum(root))
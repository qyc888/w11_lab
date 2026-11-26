class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None
root=TreeNode(10)
root.left=TreeNode(5)
root.right=TreeNode(15)
root.left.left=TreeNode(3)
root.left.right=TreeNode(7)
root.right.left=TreeNode(12)
root.right.right=TreeNode(20)
def preorder(node):
    if not node:
        return
    print(node.val, end=' ')
    preorder(node.left)
    preorder(node.right)
def inorder(node):
    if not node:
        return
    inorder(node.left)
    print(node.val, end=' ')
    inorder(node.right)
def postorder(node):
    if not node:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.val, end=' ')


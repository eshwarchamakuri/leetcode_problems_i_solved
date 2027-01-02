# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
def postorder(root,lst):
    if root is None:
        return []
    postorder(root.left,lst)
    postorder(root.right,lst)
    lst.append(root.val)
    return lst
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        return postorder(root,[])
        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return find_depth(root)

def find_depth(root: Optional[TreeNode]):
    count = 0
    if root is None:
        return 0
    
    left = find_depth(root.left)
    right = find_depth(root.right)

    return 1 + max(left, right)
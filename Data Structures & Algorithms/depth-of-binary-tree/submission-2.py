# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        maximum depth of a binary tree is the length of the longest path from the root to a node

        so then find the root length of both subtrees, and then max depth is 1+ max(left,right)

        so then

        if not root:
            return 0

        left = maxDepth(root.left)
        right = maxDepth(root.right)

        return 1 + max(left,right)
        
        '''

        if not root:
            return 0

        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return 1 + max(left,right)
        



        
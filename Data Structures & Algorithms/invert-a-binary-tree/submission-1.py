# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        '''

        given tree:

                1
            2       3

                1
            3       2


        swap the nodes of same depth, and then recursively swap all the children recursively as   well
        if not root:
            return 0

        '''

        if not root:
            return None

        root.left,root.right = root.right,root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root



        

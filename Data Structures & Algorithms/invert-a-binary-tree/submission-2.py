# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        if not root:
            return None
        root.left, root.right = root.right, root.left

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
        '''
        given tree:

                1
              /   \
             2     3

        its inverse is:
                1
              /   \
             3     2

        so you just switch the left and right subtrees

        root.left = root.right
        root.right = root.left

        return self.invertTree(root)



        '''
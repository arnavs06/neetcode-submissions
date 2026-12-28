# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        '''
        given tree:

                1
            2       3
                  /
                4

        a tree is height balanced if it's left and right subtrees differ in height by no more than 1

        so then check the depths of both of the subtrees, and then if they're different by more than 1, just return false and otherwise true

        self.balanced = True

        so then check the depths

        def depth(node):
            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)
            
            if abs(left - right) > 1:
                self.balanced = false

        return 1 + (max,left+right)

        '''

        self.balanced = True

        def depth(node):
            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)

            if abs(left - right) > 1:
                self.balanced = False

            return 1 + max(left,right)

        depth(root)
        return self.balanced
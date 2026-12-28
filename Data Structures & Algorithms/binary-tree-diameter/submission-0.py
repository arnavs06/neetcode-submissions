# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        '''

        given tree:

                1
                    2
                3       4
            5

        longest path is 3, 2->3->5

        first check if it's empty so then if not root return 0

        check depth, so
        
        self.best = 0
        def depth(node):

            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)
            self.best = max(self.best, left+right)
            return 1 + max(left,right)
        
        depth(root)
        return self.best


        check the max depth of each side, 

        longest path would be self.diameterOfBinaryTree(root.left) + self.diameterOfBinaryTree(root.right)

    
        '''

        self.best = 0
        def depth(node):
            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)
            self.best = max(left+right, self.best)

            return 1 + max(left,right)

        depth(root)

        return self.best
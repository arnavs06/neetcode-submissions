# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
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
    '''

    the diameter is the longest path between 2 nodes in a tree

    given tree:

            1
                2
            3       4
        
        5

        diameter is 3, because that's the longest path between 2 nodes 1->2->3->5 and then 5->3->2->4

        which is 3

        so then find out long each of the subtrees are, and add them together

        #store a default value for the diameter
        self.best = 0

        def depth(node):
            if not node:
                return 0

            left = depth(node.left)
            right = depth(node.right)

            self.best = max(self.best, left+right)
            return left+right

        depth(root)

        return self.best

    
      '''
        #store a default value for the diameter

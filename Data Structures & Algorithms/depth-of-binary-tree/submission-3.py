# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0


        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        return 1 + max(left,right)
        '''
        the max depth of a binary tree is the length of the root rode to the farthest down node

        so given tree:

                1
              /   \
             2     3
                  /
                 4
            
            max depth is 3
            1->3->4
            or 4->3->1

            so use dfs and find whichever subtree is the longer one of the 2 and return it

            if not root:
                return 0

            left = self.maxDepth(root.left)
            right = self.maxDepth(root.right)

            return 1 + max(left,right)

        '''
        



        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:

        '''
        first check if they're both empty, and then if one of them are empty

        and then check each left and right branch to see if they're equal, and if all the values of q match rhe values of p, and they're both the same, return true otherwise false

        '''
        if not p and not q:
            return True

        if not p or not q:
            return False

        left = self.isSameTree(p.left, q.left)
        right = self.isSameTree(p.right, q.right)

        return q.val == p.val and left and right
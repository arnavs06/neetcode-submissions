# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        '''
        given tree:


                1
            2       3
        4
    5


    return [1,3,4,5] as they are the right most values on the tree

    use bfs find each level's values, and then only return the level[-1] to the answer array


        if not root:
            return []

        ans = []

        queue = deque([root])

        while queue:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            ans.append(level[-1])

        return ans
            

        '''
        if not root:
            return []

        ans = []

        queue = deque([root])

        while queue:
            level = []
            for i in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            ans.append(level[-1])
        return ans
        
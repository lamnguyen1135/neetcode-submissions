# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:

    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        def bfs(node):
            if not node:
                return  []

            queue = deque([root])
            result = []

            while queue:
                level = []
                for i in range(len(queue)):

                    tmp = queue.popleft()
                    level.append(tmp.val)
                    

                    if tmp.left:
                        queue.append(tmp.left)
                    if tmp.right:
                        queue.append(tmp.right)
                result.append(level)
            return result
        return bfs(root)

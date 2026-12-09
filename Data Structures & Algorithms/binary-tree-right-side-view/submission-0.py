# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        def bfs(root):
            if not root:
                return []
            
            q = deque()
            q.append(root)
            result = []

            while q:
                index = len(q) - 1
                for i in range(len(q)):
                    node = q.popleft()                
                    if i == index:
                        result.append(node.val)
                    if node.left:
                        q.append(node.left)
                    if node.right:
                        q.append(node.right)
            return result
        return bfs(root)
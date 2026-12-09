# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0
        def dfs(node, maxVal):
            nonlocal count
            if not node:
                return

            maxVal = max(maxVal, node.val)
            if node.val >= maxVal:
                count += 1
            left = dfs(node.left, maxVal)
            right = dfs(node.right, maxVal)

            return
        dfs(root, float("-inf"))
        return count

            

            
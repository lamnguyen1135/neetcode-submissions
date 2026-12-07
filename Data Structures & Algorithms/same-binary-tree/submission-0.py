# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ans = True
        def dfs(pNode, qNode):
            nonlocal ans
            if not pNode and qNode:
                ans = False
                return
            if pNode and not qNode:
                ans = False
                return
            if not pNode and not qNode:
                return
                
            left = dfs(pNode.left, qNode.left)
            right = dfs(pNode.right, qNode.right)

            if pNode.val != qNode.val:
                ans = False
            
            return
        
        dfs(p, q)
        return ans
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def dfs(node):
            if not node:
                return 
            if p.val > node.val and q.val > node.val:
                j = dfs(node.right)
            
            if p.val < node.val and q.val < node.val:
                j = dfs(node.left)

            if p.val < node.val and node.val < q.val:
                j = node
            if p.val > node.val and node.val > q.val:
                j = node
            if p.val == node.val:
                j = p
            elif q.val == node.val:
                j = q
            
            return j
        return dfs(root)
            

        


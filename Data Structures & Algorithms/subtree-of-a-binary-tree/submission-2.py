# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(root, sub):
            if not root and not sub:
                return True
            if not root or not sub:
                return False
            if root.val != sub.val:
                return False
            left = sameTree(root.left, sub.left)
            right = sameTree(root.right, sub.right)

            return left and right

        def dfs(root, subRoot):
            
            if not root:
                return False
            if sameTree(root, subRoot):
                return True

            left = dfs(root.left, subRoot)
            right = dfs(root.right, subRoot)
            return left or right

        return dfs(root, subRoot)
        



            


            
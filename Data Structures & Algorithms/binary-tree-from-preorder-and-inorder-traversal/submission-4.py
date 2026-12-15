
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#understandable solution
# class Solution:
#     def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
#         if not preorder or not inorder:
#             return None
#         mid = inorder.index(preorder[0]) #index of preorder[0] in inorder
#         root = TreeNode(preorder[0]) #new node created
#         root.left = self.buildTree(preorder[1:mid+1],inorder[:mid])
#         root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])
#         return root



class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        cache = {num: i for i, num in enumerate(inorder)}
        preIndex = 0

        def dfs(left, right):
            nonlocal preIndex

            if left > right:
                return None

            root = TreeNode(preorder[preIndex])
            mid = cache[root.val]
            preIndex += 1

            root.left = dfs(left, mid - 1)
            root.right = dfs(mid + 1, right)

            return root

        return dfs(0, len(inorder) - 1)
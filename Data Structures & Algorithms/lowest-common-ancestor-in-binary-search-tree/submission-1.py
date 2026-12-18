# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ans = None
        def dfs(node):
            nonlocal ans
            if not node:
                return 0
            left_count = dfs(node.left)
            right_count = dfs(node.right)
            self_count = 1 if (node == p or node == q) else 0
            total = left_count + right_count + self_count
            if total == 2 and ans is None:
                ans = node
            return total
        dfs(root)
        return ans
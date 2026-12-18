# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #base case
        #both empty
        if not p and not q:
            return True
        #only one empty
        if not p or not q:
            return False
        # now we simply check if the values match
        if p.val!=q.val:
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not root:
            return False
        if not subRoot:
            return False

        return (
            self.isSameTree(root,subRoot) or
            self.isSubtree(root.left,subRoot) or
            self.isSubtree(root.right,subRoot)
        )
        
        

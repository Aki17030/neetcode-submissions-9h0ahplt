# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #just use the property of bt that is in order traversal is accending.
        #create the ans=[] and just do ans[k-1]
        # ans=[]
        # def inorder(root):
        #     if not root:
        #         return None
        #     inorder(root.left)
        #     ans.append(root.val)
        #     inorder(root.right)
        # inorder(root)
        # return ans[k-1]
        ans=[]
        def inorder(root):
            if not root:
                return ans
            inorder(root.left)
            ans.append(root.val)
            inorder(root.right)
        inorder(root)
        return ans[k-1]
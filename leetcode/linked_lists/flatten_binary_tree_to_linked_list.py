# https://leetcode.com/problems/flatten-binary-tree-to-linked-list/?envType=problem-list-v2&envId=linked-list
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        if root is None:
            return
        
        left = self.flatten(root.left)
        right = self.flatten(root.right)

        temp = root.right
        root.right = root.left
        root.left = None
        tail = root
        while tail.right:
            tail = tail.right
        tail.right = temp

        return root

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deleteNode(self, root, key):
        """
        :type root: Optional[TreeNode]
        :type key: int
        :rtype: Optional[TreeNode]
        """
        if root is None:
            return None #empty tree

        if key< root.val: #search the left side
            root.left = self.deleteNode(root.left, key)

        elif key> root.val: #search the right side
            root.right = self.deleteNode(root.right, key)

        else:
            #when node to be deleted is found
            if root.left is None:
                return root.right #no left child

            if root.right is None:
                return root.left #no right chils

            #if node has 2 children
            #find the smallest node in right subtree
            temp = root.right
            while temp.left:
                temp = temp.left

            #replace current node's value
            root.val = temp.val

            #delete the inorder successor
            root.right = self.deleteNode(root.right, temp.val)

        return root
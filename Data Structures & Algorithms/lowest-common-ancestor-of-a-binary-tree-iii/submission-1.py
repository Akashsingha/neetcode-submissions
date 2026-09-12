"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""


class Solution:
    def lowestCommonAncestor(self, p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        s = set()

        p_1 = p
        Q_1 = q

        while p_1 != Q_1: 
            if p_1 is None:
                p_1 = q
            else:
                p_1 = p_1.parent
            
            if Q_1 is None:
                Q_1 = p
            else:
                Q_1 = Q_1.parent


        return p_1








       


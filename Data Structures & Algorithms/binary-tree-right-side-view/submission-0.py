
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []

        cur_q = [root]
        next_q = []
        side = []

        while cur_q:
            node = cur_q[0]
            if node.left:
                next_q.append(node.left)
            if node.right:
                next_q.append(node.right)

            if len(cur_q) == 1:
                side.append(node.val)
                cur_q = next_q
                next_q = []
            else:
                cur_q = cur_q[1:]
        
        return side

        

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
        side = []

        while cur_q:
            side.append(cur_q[-1].val)
            next_q = []

            for node in cur_q:
                if node.left:
                    next_q.append(node.left)
                if node.right:
                    next_q.append(node.right)
            
            cur_q = next_q

        return side

        
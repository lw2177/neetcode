# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        queue = deque([root])
        while queue:
            lenq = len(queue)
            lst = []
            for i in range(lenq):
                node = queue.popleft()
                if node:
                    lst.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            if lst:
                ans.append(lst)
        return ans
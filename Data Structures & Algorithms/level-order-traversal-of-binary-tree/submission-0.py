# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque([root])
        ans = []
        while queue:
            length = len(queue)
            lst = []
            for i in range(length):
                myself = queue.popleft()
                if myself:
                    lst.append(myself.val)
                    queue.append(myself.left)
                    queue.append(myself.right)
            if lst:
                ans.append(lst)
        return ans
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
                popped = queue.popleft()
                if popped:
                    lst.append(popped.val)
                    queue.append(popped.left)
                    queue.append(popped.right)
            if lst:
                ans.append(lst)
        return ans if ans else []
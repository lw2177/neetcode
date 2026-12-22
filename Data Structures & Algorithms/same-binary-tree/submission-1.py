# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue1 = deque([p])
        queue2 = deque([q])
        while queue1 and queue2:
            one = queue1.pop()
            two = queue2.pop()
            if (one and not two) or (not one and two):
                return False
            if one and two and one.val != two.val:
                print(one.val, two.val)
                return False
            if one and two:
                queue1.append(one.left)
                queue1.append(one.right)
                queue2.append(two.left)
                queue2.append(two.right)
        return True
        
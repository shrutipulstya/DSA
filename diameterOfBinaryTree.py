# 543. Diameter of Binary Tree (Easy)
# https://leetcode.com/problems/diameter-of-binary-tree/

# Given the root of a binary tree, return the length of the diameter of the tree.
#
# The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through the root.
#
# The length of a path between two nodes is represented by the number of edges between them.
#
#
# Example 1:
#
# Input: root = [1,2,3,4,5]
# Output: 3
# Explanation: 3 is the length of the path [4,2,1,3] or [5,2,1,3].
#
# Example 2:
#
# Input: root = [1,2]
# Output: 1
#
#
# Constraints:
#
# 	- The number of nodes in the tree is in the range [1, 10^4].
# 	- -100 <= Node.val <= 100


import sys
from collections import deque

# tree can be 10^4 deep (like a linked list), default limit is ~1000
sys.setrecursionlimit(20000)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# BRUTE FORCE APPROACH
# longest path that bends at a node = height(left) + height(right)
# so for every node calculate heights of both sides and take the max
# height is recalculated again and again for the same nodes
# TC: O(n^2) for a skewed tree, SC: O(h) for recursion

def height(node):
    if not node:
        return 0
    return 1 + max(height(node.left), height(node.right))


def diameterBrute(root):
    if not root:
        return 0
    throughRoot = height(root.left) + height(root.right)
    return max(throughRoot, diameterBrute(root.left), diameterBrute(root.right))


# OPTIMAL APPROACH
# calculate height once per node in a single dfs, and while doing it
# update the answer with left height + right height at that node
# TC: O(n), SC: O(h) for recursion

def diameterOfBinaryTree(root):
    ans = 0

    def dfs(node):
        nonlocal ans
        if not node:
            return 0
        left = dfs(node.left)
        right = dfs(node.right)
        ans = max(ans, left + right)
        return 1 + max(left, right)

    dfs(root)
    return ans


# helper to build tree from leetcode style list
def buildTree(arr):
    if not arr:
        return None
    root = TreeNode(arr[0])
    q = deque([root])
    i = 1
    while q and i < len(arr):
        node = q.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
        i += 1
    return root


print(diameterBrute(buildTree([1, 2, 3, 4, 5])))  # 3
print(diameterBrute(buildTree([1, 2])))  # 1
print(diameterOfBinaryTree(buildTree([1, 2, 3, 4, 5])))  # 3
print(diameterOfBinaryTree(buildTree([1, 2])))  # 1

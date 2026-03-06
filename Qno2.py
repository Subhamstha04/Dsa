class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root):
    if not root:
        return 0
    
    max_sum = float('-inf')
    
    def dfs(node):
        nonlocal max_sum
        if not node:
            return 0
        
        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)
        
        # Max path through this node
        current_max = node.val + left + right
        max_sum = max(max_sum, current_max)
        
        # Return max branch for parent
        return node.val + max(left, right)
    
    dfs(root)
    return max_sum

# Example 1: root = 1, left=2, right=3
root1 = TreeNode(1, TreeNode(2), TreeNode(3))
print(max_path_sum(root1))  # 6

# Example 2: root = -10, left=9, right=20 (with 20's left=15, right=7)
root2 = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
print(max_path_sum(root2))  # 42
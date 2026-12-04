class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        lookup = {val: i for i, val in enumerate(inorder)}
        pre_idx = 0

        def dfs(left, right):
            nonlocal pre_idx

            if left > right:
                return None

            root = TreeNode(preorder[pre_idx])
            pre_idx += 1

            mid = lookup[root.val]

            root.left = dfs(left, mid - 1)
            root.right = dfs(mid + 1, right)

            return root

        return dfs(0, len(inorder) - 1)
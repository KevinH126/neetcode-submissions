class Solution:
    def getDirections(self, root: Optional[TreeNode], startValue: int, destValue: int) -> str:
        def find_path(target: int) -> List[str]:
            path = []
            stack = [[root, 0]]
            while stack:
                node, state = stack[-1]
                if state == 0:
                    if node.val == target:
                        return path
                    stack[-1][1] = 1
                    if node.left:
                        path.append("L")
                        stack.append([node.left, 0])
                elif state == 1:
                    stack[-1][1] = 2
                    if node.right:
                        path.append("R")
                        stack.append([node.right, 0])
                else:
                    stack.pop()
                    if path:
                        path.pop()
            return path

        start_path = find_path(startValue)
        dest_path = find_path(destValue)

        i = 0
        while i < len(start_path) and i < len(dest_path) and start_path[i] == dest_path[i]:
            i += 1

        return "U" * (len(start_path) - i) + "".join(dest_path[i:])

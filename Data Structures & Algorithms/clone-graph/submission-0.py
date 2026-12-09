"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visited = {}
        def dfs(old):
            if old in visited:
                return visited[old]
            
            copy = Node(old.val)
            visited[old] = copy
            for node in old.neighbors:
                copy.neighbors.append(dfs(node))
            return copy
        
        
        return dfs(node)


        
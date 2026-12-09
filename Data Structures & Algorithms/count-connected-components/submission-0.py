class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        edgelist = defaultdict(list)

        for a,b in edges:
            edgelist[a].append(b)
            edgelist[b].append(a)

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for i in edgelist[node]:
                if i not in visited:
                    dfs(i)
            return 

        visited = set()
        count = 0
        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i)
        
        return count
        
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not n:
            return True
        completed = set()
        isgray = set()
        adj = defaultdict(list)

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        def dfs(node,prev):
            if node in visit:
                return False
            visit.add(node)
            for j in adj[node] :
                if j == prev:
                    continue
                if not dfs(j,node):
                    return False
            return True
        
        visit = set()

        return dfs(0, -1) and len(visit)== n




        
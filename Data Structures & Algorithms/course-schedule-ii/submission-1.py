class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        premap = defaultdict(list)
        marked = [False for i in range(numCourses)]
        addset = set()
        res = []
        visited = set()
        def dfs(crs):
            if crs in visited:
                return False
            if premap[crs] == []:
                if crs not in addset:
                    addset.add(crs)
                    res.append(crs)
                return True
            visited.add(crs)
            for pre in premap[crs]:
                if not dfs(pre):
                    return False
            visited.remove(crs)
            premap[crs] = []
            if crs not in addset:
                addset.add(crs)
                res.append(crs)
            return True

        for crs,pre in prerequisites:
            premap[crs].append(pre)
        
        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res

        
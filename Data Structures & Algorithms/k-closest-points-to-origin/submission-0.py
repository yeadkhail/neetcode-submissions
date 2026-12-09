class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [(-math.sqrt(point[0]*point[0] + point[1] * point[1]),[point[0],point[1]]) for point in points]
        heapq.heapify(distances)

        while len(distances) > k:
            heapq.heappop(distances)
        
        return [x for (y,x) in distances] 
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [(math.sqrt(point[0]*point[0] + point[1] * point[1]),[point[0],point[1]]) for point in points]
        heapq.heapify(distances)
        result = []
        for _ in range(k):
            result.append(heapq.heappop(distances)[1])
       
        
        return result
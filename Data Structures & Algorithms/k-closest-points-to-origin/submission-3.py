class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [(point[0]*point[0] + point[1]*point[1],point) for point in points]
        heapq.heapify_max(heap)

        while len(heap) > k:
            heapq.heappop_max(heap)
        
        return [point[1] for point in heap]
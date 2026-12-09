class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            val1 = heap[0]
            heapq.heappop(heap)
            val2 = heap[0]
            heapq.heappop(heap)

            if val1 == val2:
                continue
            else:
                heapq.heappush(heap,val1 - val2)
        
        if not heap:
            return 0
        else:
            return -heap[0]
        
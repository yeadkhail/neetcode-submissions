class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = stones
        heapq.heapify_max(heap)

        while(len(heap)> 1):
            m1 = heap[0]
            heapq.heappop_max(heap)
            m2 = heap[0]
            heapq.heappop_max(heap)

            if (m1 != m2):
                heapq.heappush_max(heap,abs(m1-m2))
            
        if not heap:
            return 0
        return heap[0]
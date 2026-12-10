class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        heap = [x for x in counts.values()]
        heapq.heapify_max(heap)
        time = 0
        q = collections.deque()
        
        while q or heap:
            time = time+1

            if heap:
                curr = heapq.heappop_max(heap) - 1
                
                if curr:
                    q.append([curr,time+n])
            if q and q[0][1]==time:
                heapq.heappush_max(heap,q.popleft()[0])
        
        return time

        
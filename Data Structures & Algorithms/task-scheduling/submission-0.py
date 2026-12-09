class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        counts = Counter(tasks)
        time = 0
        heap = [-count for count in counts.values() ]
        heapq.heapify(heap)

        q = collections.deque()

        while heap or q:
            time = time +1 
            if heap:
                count = 1 + heapq.heappop(heap)
                if count:
                    q.append([count , time+n ])
            
            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])

        return time

        
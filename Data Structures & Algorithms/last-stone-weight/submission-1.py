class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-x for x in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            first = -1 * heapq.heappop(heap)
            second = -1 * heapq.heappop(heap)
            rem = first - second
            if rem > 0:
                heapq.heappush(heap, -rem)
        
        if heap:
            return heap[0] * -1
        else:
            return 0
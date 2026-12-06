import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        for n in nums:
            heapq.heappush(heap, n)
            if len(heap) > k:
                heapq.heappop(heap)
            
        return heap[0]

if __name__ == "__main__":
    import sys #Useage: python3 KthLargestElementInArray.py 4 3 2 3 1 2 4 5 5 6 (k first, then nums)

    k = int(sys.argv[1])
    values = [int(arg) for arg in sys.argv[2:]]
    obj = Solution().findKthLargest(values, k)
    print(obj)
    
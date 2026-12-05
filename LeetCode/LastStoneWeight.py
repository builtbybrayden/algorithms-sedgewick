import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)
            if y != x:
                heapq.heappush_max(stones, y - x)
        return stones[0] if stones else 0

if __name__ == "__main__":
    import sys #Useage: python3 LastStoneWeight.py 2 7 4 1 8 1

    stones = [int(arg) for arg in sys.argv[1:]]
    print(Solution().lastStoneWeight(stones))
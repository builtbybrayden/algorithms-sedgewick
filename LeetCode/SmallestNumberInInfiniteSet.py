import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.heap = list(range(1, 1001))
        self.present = set(self.heap)
    
    def popSmallest(self) -> int:
        n = heapq.heappop(self.heap)
        self.present.remove(n)
        return n

    def addBack(self, num: int) -> None:
        if num not in self.present:
            self.present.add(num)
            heapq.heappush(self.heap, num)

if __name__ == "__main__":
    # Useage: python3 SmallestNumberInInfiniteSet.py

    s = SmallestInfiniteSet()
    s.addBack(2) # 2 is already in list so nothing changes
    assert s.popSmallest() == 1
    assert s.popSmallest() == 2
    assert s.popSmallest() == 3
    s.addBack(1) # 1 was popped so it goes back in as smallest
    assert s.popSmallest() == 1
    assert s.popSmallest() == 4
    assert s.popSmallest() == 5
    print("Leetcode example 1 test passed")
    

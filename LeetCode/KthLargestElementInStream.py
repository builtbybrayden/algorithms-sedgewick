import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []
        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]

if __name__ == "__main__":
    import sys #Useage: python3 KthLargestElementInStream.py 3 4 5 8 2 followed by each of these numbers in the prompt: 3 5 10 9 4

    k = int(sys.argv[1])
    values = [int(arg) for arg in sys.argv[2:]]
    obj = KthLargest(k, values)
    while True:
        user_input = input("Enter a value (or type 'done' to finish): ")

        if user_input.lower() == "done":
            break

        print(obj.add(int(user_input)))
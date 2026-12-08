class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return None
            
        oddHead = head
        oddTail = head
        evenHead = None
        evenTail = None
        node = head.next
        i = 1
        while node is not None:
            i += 1
            if i == 2:
                evenHead = node
                evenTail = node
                node = node.next
            elif i % 2 == 0:
                evenTail.next = node
                evenTail = node
                node = node.next
            else:
                oddTail.next = node
                oddTail = node
                node = node.next

        if evenTail is not None:
            evenTail.next = None
        oddTail.next = evenHead
        return oddHead

def to_list(head, limit=10_000):
    out = []
    while head is not None:
        out.append(head.val)
        if len(out) > limit:
            raise AssertionError("cycle detected: list never reaches None")
        head = head.next
    return out

def build_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head

if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 4, 5],       [1, 3, 5, 2, 4]),        # LeetCode example 1
        ([2, 1, 3, 5, 6, 4, 7], [2, 3, 6, 7, 1, 5, 4]),  # LeetCode example 2
        ([1, 2, 3, 4],          [1, 3, 2, 4]),           # even length
        ([1, 2, 3],             [1, 3, 2]),              # the case that made a cycle
        ([1, 2],                [1, 2]),
        ([1],                   [1]),                    # no even nodes
        ([],                    []),                     # empty list
    ]

    for values, expected in tests:
        result = to_list(Solution().oddEvenList(build_list(values)))
        assert result == expected, f"{values}: expected {expected}, got {result}"
        print(f"passed: {values} -> {result}")

    print("All tests passed")
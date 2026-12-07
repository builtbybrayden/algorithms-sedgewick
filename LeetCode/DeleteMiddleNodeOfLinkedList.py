class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        length = 0
        current = head
        while current is not None:
            length += 1
            current = current.next

        middle = length // 2
        current = head
        previous = None
        for i in range(middle):
            previous = current
            current = current.next
        
        if current.next is not None:
            previous.next = current.next
            return head
        elif previous is not None:
            previous.next = None
            return head
        else:
            return None

def build_list(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head

def print_list(head):
    node = head
    while node is not None:
        print(node.val, end=" -> ")
        node = node.next
    print("None")

if __name__ == "__main__":
    # Usage: python3 DeleteMiddleNodeOfLinkedList.py
    print("Original List:")
    head = build_list([1, 3, 4, 7, 1, 2, 6])
    print_list(head)

    head = Solution().deleteMiddle(head)
    print("Middle Deleted:")
    print_list(head)

    
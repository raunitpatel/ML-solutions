class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(l1: "ListNode", l2: "ListNode") -> "ListNode":
    """
    l1, l2: heads of linked lists holding the digits of two non-negative
            numbers, least significant digit first (342 is 2 -> 4 -> 3)

    Returns:
        The head of a new linked list holding the digits of l1 + l2 in the
        same format. Add digit by digit with a carry.
    """
    curr1 = l1
    curr2 = l2
    curr = ListNode()
    ans = curr
    carry = 0
    while curr1 != None and curr2 != None:
        carry += curr1.val + curr2.val
        ans.next = ListNode(carry % 10)
        carry = carry // 10
        ans = ans.next
        curr1 = curr1.next
        curr2 = curr2.next

    while curr1 != None:
        carry += curr1.val
        ans.next = ListNode(carry % 10)
        carry = carry // 10
        ans = ans.next
        curr1 = curr1.next

    while curr2 != None:
        carry += curr2.val
        ans.next = ListNode(carry % 10)
        carry = carry // 10
        ans = ans.next
        curr2 = curr2.next

    if carry != 0:
        ans.next = ListNode(carry % 10)

    return curr.next

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # STEP 1: Find the middle of the list
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # STEP 2: Reverse the second half

        # Save where the second half starts
        second = slow.next

        # Cut the list into two halves
        prev = slow.next = None

        while second:
            # Save the next node before changing its direction
            tmp = second.next

            # Make the current node point backwards
            second.next = prev

            # Move prev to the node we just reversed
            prev = second

            # Move to the next node we saved
            second = tmp

        # STEP 3: Merge both halves

        # Start at the beginning of each half
        first, second = head, prev

        while second:
            # Save the next nodes so we don't lose them
            tmp1, tmp2 = first.next, second.next

            # Attach a node from the second half
            first.next = second

            # Attach the remaining first half after it
            second.next = tmp1

            # Move both pointers forward
            first, second = tmp1, tmp2
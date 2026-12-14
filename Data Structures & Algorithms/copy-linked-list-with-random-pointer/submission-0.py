"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        # Keep track of which original node belongs to which copied node
        oldToCopy = {None: None}

        cur = head

        # First pass: Make a copy of every node
        while cur:

            # Make a new node with the same value
            copy = Node(cur.val)

            # Remember which copy belongs to this original node
            oldToCopy[cur] = copy

            # Move to the next original node
            cur = cur.next

        cur = head

        # Second pass: Connect next and random pointers
        while cur:

            # Find the copy of the current original node
            copy = oldToCopy[cur]

            # Connect our copied node to the copy of the next original node
            copy.next = oldToCopy[cur.next]

            # Connect our copied node to the copy of the random original node
            copy.random = oldToCopy[cur.random]

            # Move to the next original node
            cur = cur.next

        # Return the first node of our copied linked list
        return oldToCopy[head]

        
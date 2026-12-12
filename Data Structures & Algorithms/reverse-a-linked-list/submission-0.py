# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev_node = None
        current_node = head

        while current_node != None:
            #setting the NORMAL next to original, saving the next node
            original_next_iteration_node = current_node.next

            #Reverse the pointer
            current_node.next = prev_node
            #curr.next = None

            # Setting previous to the head
            prev_node = current_node

            # Loop advancer, original_next_iteration_node is alr set to next
            current_node = original_next_iteration_node
        return prev_node
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        if not head:
            return None
        
        #bucket results
        
        new_list = list(loop_through_linked_list(head))

        #remove the nth node from end of the list

        new_list.pop(-n)

        #handles case where removing the node leavea
        #list empty

        if not new_list:
            return None

        relink(new_list)

        return new_list[0]

#link the nodes back after working with a list
#
def relink(nodes: list[ListNode]):
    for index, node in enumerate(nodes):
        is_last = index == len(nodes) - 1
        node.next = None if is_last else nodes[index + 1]
        #if we are at the last place, node.next = None,
        #else, set next to the position after index
                

#iterator
def loop_through_linked_list(head: ListNode):
    curr = head

    while curr:
        yield curr
        curr = curr.next
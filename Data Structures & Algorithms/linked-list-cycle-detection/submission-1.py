# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        #lets use a set to find out which node we've visited
        #if we've seen the node in visited, we know there is a cycle
        #if not add it and return False

        visited = set()
        for node in self.loop_through_linked_list(head):
            if node in visited:
                return True
            visited.add(node)
        return False
        

    #iterator
    def loop_through_linked_list(self, head: ListNode):
        curr = head

        while curr is not None:
            yield curr
            curr = curr.next
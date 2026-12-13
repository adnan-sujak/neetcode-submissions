# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if head is None:
            return None
        
        #iterate through list and store it in a "bucket"
        original_values = list(self.loop_through(head))

        front = True
        reordered = []
        

        #if front is true, pop(0) the first item, shift every item left and store it       in another list
        #if not, pop() (removes the last item) and append
        # the above two notes basically alternate taking the first node and last node
        #negate front
        #convert the list back to a LL


        while original_values:
            if front:
                reordered.append(original_values.pop(0))
            else:
                reordered.append(original_values.pop())
            front = not front
        self.to_linked_list(reordered)
        return


    
    def to_linked_list(self, nodes):
        #loop through list, if index is the last one, node.next should be none since its the tail
        for index, node in enumerate(nodes):
            if index == len(nodes) - 1:
                node.next = None
                continue
            node.next = nodes[index + 1]
            #if we're not at the end, set next = to the next item in the list
        return nodes[0]
        #return the first item since its linked
        
    

    def loop_through(self, head: ListNode):

        curr = head

        while curr is not None:
            yield curr
            curr = curr.next
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # lists = [ (1)->(2)->(4), (1)->(3)->(5) ]
        my_list = [
            iter_values(head)
            for head in lists
            if head is not None
        ]
        flattened = list(flatten(my_list))
        
        flattened.sort()

        return to_linked(flattened)

        print(flattened)
        

def iter_values(head: ListNode):
    curr = head
    while curr:
        yield curr.val
        curr = curr.next

def flatten(arrays):
    for array in arrays:
        for inner in array:
            yield inner

def to_linked(array):
    if not array:
        return None

    nodes = [
        ListNode(num)
        for num in array # no links
    ]
    #nodes2 = []
    #for num in array:
    #    nodes2.append(ListNode(num))
    
    for index, curr_node in enumerate(nodes[:-1]):
        curr_node.next = nodes[index + 1]

    return nodes[0]

        

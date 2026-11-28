# https://leetcode.com/problems/sort-list/description/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        # Merge sort algorithm is based on the concept of divide and conquer.
        # Divide the list into single elements. A single element list is always sorted. 
        # Then start merging these single element lists in sorted order. 

        # Base case check
        if head is None or head.next is None:
            return head

        # Using the slow and fast pointer technique to split the list into halves
        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        right = slow.next
        slow.next = None # Remove the link. Now head just points to the first half of the linked list

        left = self.sortList(head)
        right = self.sortList(right)

        return self.merge(left, right)
    
    def merge(self, left: ListNode, right: ListNode) -> ListNode:
        head = ListNode(0)
        curr = head

        while left and right:
            if left.val <= right.val:
                curr.next = left
                left = left.next
            else:
                curr.next = right
                right = right.next
            
            curr = curr.next # Move curr pointer to the next node. 
            
        if left:
            curr.next = left
        else:
            curr.next = right
        
        return head.next
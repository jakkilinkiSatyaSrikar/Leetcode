# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        list1 = []
        list2 = []
        h1 = l1
        h2 = l2
        final = []
        borrow = 0
        h1flag = False
        h2flag = False
        last_position_of_l1 = None
        last_position_of_l2 = None
        while h1!=None or h2!=None:
            if h1 == None:
                val = h2.val + borrow
            elif h2 == None:
                val = h1.val + borrow
            else:
                val = h1.val + h2.val + borrow
            borrow = 0
            print("val:",val)
            if val>9:
                val = str(val)
                borrow = int(val[0])
                val = int(val[-1])
                if h1!=None:
                    h1.val = val
                if h2!=None:
                    h2.val = val
            else:
                if h1:
                    h1.val = val
                if h2:
                    h2.val = val
            if h1!=None:
                if(h1.next==None and h2flag!=True):
                    h1flag = True
            if h2!=None:
                if(h2.next==None and h1flag!=True):
                    h2flag = True
            if h1!=None:
                h1 = h1.next
            if h2!=None:
                h2 = h2.next
        h1 = l1
        h2 = l2
        if borrow!=0 and h1flag:
            while h2.next!=None:
                h2=h2.next
            h2.next = ListNode(borrow)
            return l2
        if borrow!=0 and h2flag:
            while h1.next!=None:
                h1=h1.next
            h1.next = ListNode(borrow)
            return l1
        if h1flag:
            return l2
        else:
            return l1
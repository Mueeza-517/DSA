from node import Node

class LinkedList:
    def __init__(self):
        self.head = None

   
    def insertAtHead(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insertAtEnd(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

  
    def insertNode(self, index, data):
        if index == 0:
            self.insertAtHead(data)
            return
        new_node = Node(data)
        temp = self.head
        for _ in range(index - 1):
            if temp is None:
                return
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node

    
    def displayList(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

   
    def findNode(self, data):
        temp = self.head
        while temp:
            if temp.data == data:
                return True
            temp = temp.next
        return False

    def deleteNode(self, data):
        while self.head and self.head.data == data:
            self.head = self.head.next
        temp = self.head
        while temp and temp.next:
            if temp.next.data == data:
                temp.next = temp.next.next
            else:
                temp = temp.next

   
    def deleteFromStart(self):
        if self.head:
            self.head = self.head.next

    
    def deleteFromEnd(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None

 
    def reverseList(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # Merge Sort on linked list
    def sortList(self):
        self.head = self._mergeSort(self.head)

    def _mergeSort(self, head):
        if head is None or head.next is None:
            return head
        middle = self._getMiddle(head)
        next_to_middle = middle.next
        middle.next = None
        left = self._mergeSort(head)
        right = self._mergeSort(next_to_middle)
        return self._sortedMerge(left, right)

    def _getMiddle(self, head):
        if head is None:
            return head
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _sortedMerge(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        if a.data <= b.data:
            result = a
            result.next = self._sortedMerge(a.next, b)
        else:
            result = b
            result.next = self._sortedMerge(a, b.next)
        return result

   
    def removeDuplicates(self):
        seen = set()
        temp = self.head
        prev = None
        while temp:
            if temp.data in seen:
                prev.next = temp.next
            else:
                seen.add(temp.data)
                prev = temp
            temp = temp.next

    
    def mergeLists(self, list2):
        dummy = Node(0)
        tail = dummy
        a = self.head
        b = list2.head
        while a and b:
            if a.data <= b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a or b
        new_list = LinkedList()
        new_list.head = dummy.next
        return new_list

  
    def intersectionLists(self, list2):
        set1 = set()
        temp = self.head
        while temp:
            set1.add(temp.data)
            temp = temp.next
        new_list = LinkedList()
        temp = list2.head
        while temp:
            if temp.data in set1:
                new_list.insertAtEnd(temp.data)
            temp = temp.next
        return new_list


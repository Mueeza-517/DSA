import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from linkedlist import LinkedList
from dlinkedlist import DoublyLinkedList
from stack_array import StackArray
from stack_linked import StackLinked
from queue_array import QueueArray
from queue_linked import QueueLinked

if __name__ == "__main__":
    print("===== LINKED LIST =====")
    ll = LinkedList()
    ll.insertAtEnd(5)
    ll.insertAtEnd(3)
    ll.insertAtEnd(8)
    ll.insertAtHead(2)
    ll.insertNode(2,1)
    print("Original list:")
    ll.displayList()
    
    ll.sortList()
    print("Sorted list (Merge Sort):")
    ll.displayList()
    ll.reverseList()
    print("Reversed list:")
    ll.displayList()
   
      
    print("\n===== DOUBLY LINKED LIST =====")
    dll = DoublyLinkedList()
    dll.insertAtEnd(10)
    dll.insertAtEnd(20)
    dll.insertAtHead(5)
    dll.displayForward()

    print("\n===== STACK (Array) =====")
    sa = StackArray(3)
    sa.push(10)
    sa.push(20)
    print("Top:", sa.peek())
    print("Pop:", sa.pop())

    print("\n===== STACK (Linked List) =====")
    sl = StackLinked()
    sl.push(11)
    sl.push(22)
    print("Top:", sl.peek())
    print("Pop:", sl.pop())

    print("\n===== QUEUE (Array) =====")
    qa = QueueArray(3)
    qa.enqueue(1)
    qa.enqueue(2)
    print("Front:", qa.peek())
    print("Dequeue:", qa.dequeue())

    print("\n===== QUEUE (Linked List) =====")
    ql = QueueLinked()
    ql.enqueue(100)
    ql.enqueue(200)
    print("Front:", ql.peek())
    print("Dequeue:", ql.dequeue())
    

    
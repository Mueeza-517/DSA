
class Node:
    """A simple Node for a singly linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None


class DNode:
    """A Node for a doubly linked list (has both next and prev pointers)."""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

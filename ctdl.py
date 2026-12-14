class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def enqueue(self, value):
        new_node = Node(value)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        if self._size == 0:
            self.tail = None
        return val

    def roi_hang(self, value):
        prev = None
        curr = self.head
        while curr is not None:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                    if self.head is None:
                        self.tail = None
                else:
                    prev.next = curr.next
                    if curr.next is None:
                        self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next
        return False

    def to_list(self):
        res = []
        curr = self.head
        while curr is not None:
            res.append(curr.value)
            curr = curr.next
        return res


class LinkedStack:
    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        val = self.head.value
        self.head = self.head.next
        self._size -= 1
        return val

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.head.value

    def clear(self):
        self.head = None
        self._size = 0

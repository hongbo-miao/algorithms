class Node:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.prev: Node | None = None
        self.next: Node | None = None


class Deque:
    def __init__(self) -> None:
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self._size = 0

    def push_front(self, x: int) -> None:
        node = Node(x)
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        self._size += 1

    def push_back(self, x: int) -> None:
        node = Node(x)
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node
        self._size += 1

    def pop_front(self) -> int | None:
        if self.is_empty():
            return None
        node = self.head.next
        self.head.next = node.next
        node.next.prev = self.head
        self._size -= 1
        return node.val

    def pop_back(self) -> int | None:
        if self.is_empty():
            return None
        node = self.tail.prev
        self.tail.prev = node.prev
        node.prev.next = self.tail
        self._size -= 1
        return node.val

    def front(self) -> int | None:
        if self.is_empty():
            return None
        return self.head.next.val

    def back(self) -> int | None:
        if self.is_empty():
            return None
        return self.tail.prev.val

    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0


def to_list(dq: Deque) -> list[int]:
    res = []
    curr = dq.head.next
    while curr is not dq.tail:
        res.append(curr.val)
        curr = curr.next
    return res


def to_list_reversed(dq: Deque) -> list[int]:
    res = []
    curr = dq.tail.prev
    while curr is not dq.head:
        res.append(curr.val)
        curr = curr.prev
    return res


def test_empty():
    dq = Deque()
    assert dq.size() == 0
    assert dq.is_empty()
    assert to_list(dq) == []


def test_push_back():
    dq = Deque()
    dq.push_back(1)
    dq.push_back(2)
    dq.push_back(3)
    assert to_list(dq) == [1, 2, 3]
    assert to_list_reversed(dq) == [3, 2, 1]
    assert dq.size() == 3
    assert not dq.is_empty()


def test_push_front():
    dq = Deque()
    dq.push_front(1)
    dq.push_front(2)
    dq.push_front(3)
    assert to_list(dq) == [3, 2, 1]
    assert to_list_reversed(dq) == [1, 2, 3]
    assert dq.size() == 3


def test_mixed_push():
    dq = Deque()
    dq.push_back(10)
    dq.push_back(20)
    dq.push_front(5)
    dq.push_front(1)
    assert to_list(dq) == [1, 5, 10, 20]
    assert to_list_reversed(dq) == [20, 10, 5, 1]
    assert dq.size() == 4


def test_pop():
    dq = Deque()
    for x in [1, 5, 10, 20]:
        dq.push_back(x)

    assert dq.pop_front() == 1
    assert dq.pop_back() == 20
    assert to_list(dq) == [5, 10]
    assert to_list_reversed(dq) == [10, 5]
    assert dq.pop_front() == 5
    assert dq.pop_back() == 10
    assert dq.size() == 0
    assert dq.is_empty()
    assert to_list(dq) == []


def test_pop_empty():
    dq = Deque()
    assert dq.pop_front() is None
    assert dq.pop_back() is None
    assert dq.size() == 0
    assert to_list(dq) == []


def test_front_back():
    dq = Deque()
    dq.push_back(10)
    assert dq.front() == 10
    assert dq.back() == 10

    dq.push_back(20)
    dq.push_front(5)
    assert dq.front() == 5
    assert dq.back() == 20
    assert dq.size() == 3
    assert to_list(dq) == [5, 10, 20]


def test_front_back_empty():
    dq = Deque()
    assert dq.front() is None
    assert dq.back() is None


def test_size_and_is_empty():
    dq = Deque()
    assert dq.is_empty()
    dq.push_back(1)
    assert not dq.is_empty()
    assert dq.size() == 1
    dq.push_front(2)
    assert dq.size() == 2
    dq.pop_back()
    dq.pop_front()
    assert dq.is_empty()
    assert dq.size() == 0


def test_reuse_after_empty():
    dq = Deque()
    dq.push_back(1)
    dq.pop_front()
    dq.pop_front()
    dq.push_front(2)
    dq.push_back(3)
    assert to_list(dq) == [2, 3]
    assert to_list_reversed(dq) == [3, 2]
    assert dq.size() == 2


if __name__ == "__main__":
    test_empty()
    test_push_back()
    test_push_front()
    test_mixed_push()
    test_pop()
    test_pop_empty()
    test_front_back()
    test_front_back_empty()
    test_size_and_is_empty()
    test_reuse_after_empty()
    print("all tests passed")

# https://www.hack2hire.com/question-bank/questions/coding-questions/68d84f7eae12841706c1fc80/practice?questionId=68d84fa6ae12841706c1fc81&collectionKey=hack2hire-50-picks

from collections import deque


# To achieve amortized O(1) time complexity for all operations,
# we use a primary queue along with two auxiliary double-ended queues (deques)
# to keep track of the minimum and maximum values.
class MinMaxQueue:
    def __init__(self):
        self.q = deque()  # all elements, FIFO order
        self.minQ = deque()  # non-decreasing; front is the current min
        self.maxQ = deque()  # non-increasing; front is the current max

    def enqueue(self, element: int) -> None:
        self.q.append(element)

        # Elements larger than the new one can never be the min again
        # (the new one outlives them), so discard them.
        while self.minQ and self.minQ[-1] > element:
            self.minQ.pop()
        self.minQ.append(element)

        # Likewise, smaller elements can never be the max again.
        while self.maxQ and self.maxQ[-1] < element:
            self.maxQ.pop()
        self.maxQ.append(element)

    def dequeue(self) -> int:
        val = self.q.popleft()
        if self.minQ[0] == val:
            self.minQ.popleft()
        if self.maxQ[0] == val:
            self.maxQ.popleft()
        return val

    def getMin(self) -> int:
        return self.minQ[0]

    def getMax(self) -> int:
        return self.maxQ[0]

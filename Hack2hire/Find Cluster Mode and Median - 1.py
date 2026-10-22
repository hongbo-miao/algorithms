# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6935ba711553144e303f6769/practice?questionId=69361ab01553144e303f6805

from typing import List


class Worker:
    def __init__(self, workerId: int, k: int, localData: List[int], cluster):
        self.workerId = workerId
        self.k = k
        self.localData = localData
        self.cluster = cluster

    # Sends a string-represented payload data to the specified worker
    # asynchronously. You should NOT modify this method.
    def sendAsyncMessage(self, targetWorkerId: int, payload: str):
        self.cluster.sendAsyncMessage(targetWorkerId, payload)

    # Receives a string-represented payload data from the worker's mailbox. You
    # should NOT modify this method.
    def receive(self) -> str:
        return self.cluster.receive(self.workerId)

    # >>> ADDED
    def _collect_messages(self, expected_done_count: int):
        """Reads mailbox until `expected_done_count` DONE messages arrive."""
        records, done_received = [], 0
        while done_received < expected_done_count:
            msg = self.receive()
            if msg.startswith("DATA"):
                records.append([int(x) for x in msg.split()[1:]])
            elif msg == "DONE":
                done_received += 1
        return records

    def sendCount(self, pivot: int):
        """Counts local values <= pivot and sends the count to Worker 0."""
        count = sum(1 for val in self.localData if val <= pivot)
        self.sendAsyncMessage(0, f"DATA {count}")
        self.sendAsyncMessage(0, "DONE")

    def aggregateCount(self) -> int:
        """Worker 0 sums counts received from all k workers."""
        # Receives signals from all k workers (Worker 0 to k-1) -> waits for k 'DONE' signals
        records = self._collect_messages(expected_done_count=self.k)
        return sum(row[0] for row in records)
    # <<< ADDED


class Cluster:
    def __init__(self, data: List[int], k: int):
        self.k = k

        self.shards = []
        for i in range(k):
            self.shards.append([])

        totalSize = len(data)
        baseSize = totalSize // k
        remainder = totalSize % k

        index = 0
        for w in range(k):
            chunkSize = baseSize
            if w < remainder:
                chunkSize = chunkSize + 1
            for j in range(chunkSize):
                self.shards[w].append(data[index])
                index = index + 1

        self.mailboxes = {}
        self.readIndices = {}
        for i in range(k):
            self.mailboxes[i] = []
            self.readIndices[i] = 0

        self.workers = [None] * k
        for i in range(k):
            self.workers[i] = Worker(i, k, self.shards[i], self)

    def sendAsyncMessage(self, targetWorkerId: int, payload: str):
        self.mailboxes[targetWorkerId].append(payload)

    def receive(self, workerId: int) -> str:
        myMailbox = self.mailboxes[workerId]
        idx = self.readIndices[workerId]
        if idx < len(myMailbox):
            self.readIndices[workerId] = idx + 1
            return myMailbox[idx]

        return ""

    # >>> ADDED (Cluster helper methods)
    def countLessEqual(self, pivot: int) -> int:
        """Returns total elements across all workers that are <= pivot."""
        for w in self.workers:
            w.sendCount(pivot)
        return self.workers[0].aggregateCount()

    def kthSmallest(self, rank: int) -> int:
        """Binary search value range to find smallest x where count(<= x) >= rank + 1."""
        l = -(10**9)
        r = 10**9

        while l < r:
            m = (l + r) // 2
            if self.countLessEqual(m) < rank + 1:
                l = m + 1
            else:
                r = m

        # End condition: l == r
        return l
    # <<< ADDED

    def findMedian(self) -> float:
        # >>> ADDED
        # 1. Total elements in cluster
        total_elements = self.countLessEqual(10**9)

        # 2. Find the two middle elements (for odd N, both ranks refer to the same element)
        left_val = self.kthSmallest((total_elements - 1) // 2)
        right_val = self.kthSmallest(total_elements // 2)

        return (left_val + right_val) / 2.0
        # <<< ADDED

    @staticmethod
    def main():
        Cluster.test1()
        Cluster.test2()
        Cluster.test3()
        Cluster.test4()

    @staticmethod
    def test1():
        print("===== Test 1 =====")
        data = [1, 3, 5]
        cluster = Cluster(data, 2)
        print(cluster.findMedian())  # Expected: 3.0

    @staticmethod
    def test2():
        print("===== Test 2 =====")
        data = [1, 2, 3, 4]
        cluster = Cluster(data, 3)
        print(cluster.findMedian())  # Expected: 2.5

    @staticmethod
    def test3():
        print("===== Test 3 =====")
        data = []
        for i in range(50):
            data.append(10)
        for i in range(30):
            data.append(20)
        for i in range(20):
            data.append(-5)
        cluster = Cluster(data, 5)
        print(cluster.findMedian())  # Expected: 10.0

    @staticmethod
    def test4():
        print("===== Test 4 =====")
        data = [10, 20, 30]
        cluster = Cluster(data, 5)
        print(cluster.findMedian())  # Expected: 20.0


if __name__ == "__main__":
    Cluster.main()

# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/6935ba711553144e303f6769/practice?questionId=6935ba921553144e303f676a

from collections import Counter


class Worker:
    def __init__(self, workerId, k, localData, cluster):
        self.workerId = workerId
        self.k = k
        self.localData = localData
        self.cluster = cluster

    # Sends a string-represented payload data to the specified worker
    # asynchronously. You should NOT modify this method.
    def sendAsyncMessage(self, targetWorkerId, payload):
        self.cluster.sendAsyncMessage(targetWorkerId, payload)

    # Receives a string-represented payload data from the worker's mailbox. You
    # should NOT modify this method.
    def receive(self):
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

    @staticmethod
    def _pick_best_candidate(candidate_pairs):
        """Highest count wins; ties broken by smaller value."""
        # (count, -value): higher count wins; for equal counts, smaller value yields larger -value
        return max(candidate_pairs, key=lambda pair: (pair[1], -pair[0]))

    def scatterFreq(self):
        """Step 1: Count local frequencies and route each (value, count) to its modulo owner."""
        local_counts = Counter(self.localData)
        for val, count in local_counts.items():
            owner_id = val % self.k
            self.sendAsyncMessage(owner_id, f"DATA {val} {count}")

        for target_id in range(self.k):
            self.sendAsyncMessage(target_id, "DONE")

    def aggregateFreq(self):
        """Step 2: Sum counts for values assigned to this worker, returning local mode."""
        owned_totals = Counter()
        # Receives signals from all k workers (Worker 0 to k-1) -> waits for k 'DONE' signals
        records = self._collect_messages(expected_done_count=self.k)
        for row in records:
            val, count = row[0], row[1]
            owned_totals[val] += count

        return self._pick_best_candidate(owned_totals.items()) if owned_totals else None

    def reportLocal(self, local_mode):
        """Step 3a: Non-zero workers forward their local mode candidate to Worker 0."""
        if local_mode is not None:
            self.sendAsyncMessage(0, f"DATA {local_mode[0]} {local_mode[1]}")
        self.sendAsyncMessage(0, "DONE")

    def gatherGlobal(self, my_local_mode):
        """Step 3b: Worker 0 aggregates all candidates to determine the global mode."""
        # Excluding Worker 0 itself, the remaining k - 1 workers send 'DONE' -> waits for k - 1 'DONE' signals
        records = self._collect_messages(expected_done_count=self.k - 1)
        candidates = [tuple(row) for row in records]
        if my_local_mode is not None:
            candidates.append(my_local_mode)

        return self._pick_best_candidate(candidates)[0] if candidates else None
    # <<< ADDED


class Cluster:
    def __init__(self, data, k):
        self.k = k

        self.shards = []
        for i in range(k):
            self.shards.append([])

        # Distribute data evenly across workers
        totalSize = len(data)
        baseSize = totalSize // k
        remainder = totalSize % k

        index = 0
        for w in range(k):
            chunkSize = baseSize + (1 if w < remainder else 0)
            for j in range(chunkSize):
                self.shards[w].append(data[index])
                index += 1

        self.mailboxes = {}
        self.readIndices = {}
        for i in range(k):
            self.mailboxes[i] = []
            self.readIndices[i] = 0

        self.workers = [None] * k
        for i in range(k):
            self.workers[i] = Worker(i, k, self.shards[i], self)

    def sendAsyncMessage(self, targetWorkerId, payload):
        self.mailboxes[targetWorkerId].append(payload)

    def receive(self, workerId):
        myMailbox = self.mailboxes[workerId]
        idx = self.readIndices[workerId]
        if idx < len(myMailbox):
            self.readIndices[workerId] = idx + 1
            return myMailbox[idx]

        return ""

    def findMode(self):
        # >>> ADDED
        # 1. Scatter: Every worker routes local counts to designated value owners
        for w in self.workers:
            w.scatterFreq()

        # 2. Aggregate: Each worker sums counts for its owned values and picks its local mode
        local_modes = [w.aggregateFreq() for w in self.workers]

        # 3. Gather: Workers 1..k-1 report local modes to Worker 0
        for i in range(1, self.k):
            self.workers[i].reportLocal(local_modes[i])

        # Worker 0 picks the global winner
        return self.workers[0].gatherGlobal(local_modes[0])
        # <<< ADDED

    @staticmethod
    def main():
        Cluster.test1()
        Cluster.test2()
        Cluster.test3()

    @staticmethod
    def test1():
        print("===== Test 1 =====")
        data = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
        cluster = Cluster(data, 3)
        print(cluster.findMode())  # Expected: 4

    @staticmethod
    def test2():
        print("===== Test 2 =====")
        data = [1, 2, 3, 1, 2, 3]
        cluster = Cluster(data, 2)
        print(cluster.findMode())  # Expected: 1

    @staticmethod
    def test3():
        print("===== Test 3 =====")
        data = []
        for i in range(100):
            data.append(7)
        for i in range(50):
            data.append(3)
        for i in range(30):
            data.append(11)
        for i in range(20):
            data.append(5)
        cluster = Cluster(data, 10)
        print(cluster.findMode())  # Expected: 7


if __name__ == "__main__":
    Cluster.main()

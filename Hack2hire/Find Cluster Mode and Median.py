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

    # --- TODO: Begin ---
    # Read messages until `expectedDone` DONE signals arrive.
    # Returns the (value, count) pairs received along the way.
    def _collect(self, expectedDone):
        pairs, done = [], 0
        while done < expectedDone:
            msg = self.receive()
            if msg.startswith("DATA"):
                _, value, count = msg.split()
                pairs.append((int(value), int(count)))
            elif msg == "DONE":
                done += 1
        return pairs

    # Highest count wins; ties go to the smaller value.
    @staticmethod
    def _best(pairs):
        # lambda p: (-p[1], p[0]) takes one pair p and returns (-count, value).
        # The minus sign flips the count so that bigger counts become smaller numbers.
        # The key (-count, value) means “highest count first, then smallest value”, and min simply picks the best one under that rule.
        return min(pairs, key=lambda p: (-p[1], p[0]))

    # Step 1: count the local shard and send each (value, count) to its owner.
    def scatterFreq(self):
        freq = {}
        for v in self.localData:
            freq[v] = freq.get(v, 0) + 1

        for value, count in freq.items():
            self.sendAsyncMessage(value % self.k, f"DATA {value} {count}")

        # Tell every worker (including self) that we're finished sending.
        for target in range(self.k):
            self.sendAsyncMessage(target, "DONE")

    # Step 2: sum counts for the values this worker owns, return the local mode.
    def aggregateFreq(self):
        owned = {}
        for value, count in self._collect(self.k):  # one DONE from each worker
            owned[value] = owned.get(value, 0) + count
        return self._best(list(owned.items())) if owned else None

    # Step 3a: workers 1..k-1 send their local mode to worker 0.
    def reportLocal(self, localMode):
        if localMode is not None:
            self.sendAsyncMessage(0, f"DATA {localMode[0]} {localMode[1]}")
        self.sendAsyncMessage(0, "DONE")

    # Step 3b: worker 0 combines all local modes into the global mode.
    def gatherGlobal(self, myLocalMode):
        candidates = self._collect(self.k - 1)  # one DONE from each other worker
        if myLocalMode is not None:
            candidates.append(myLocalMode)
        return self._best(candidates)[0] if candidates else None

    # --- TODO: End ---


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
        # TODO: Implement findMode logic.
        # 1. Every worker scatters its local counts to the value owners.
        for w in self.workers:
            w.scatterFreq()

        # 2. Every worker aggregates the counts for the values it owns.
        localModes = [w.aggregateFreq() for w in self.workers]

        # 3. Workers 1..k-1 report to worker 0, which picks the global mode.
        for i in range(1, self.k):
            self.workers[i].reportLocal(localModes[i])

        return self.workers[0].gatherGlobal(localModes[0])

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

# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6916140a3f8671d8f7a56641/practice?questionId=691614103f8671d8f7a56642


class Node:
    def __init__(self, id, parentId, childIds, cluster):
        self.id = id
        self.parentId = parentId
        self.childIds = childIds[:] if childIds is not None else []
        self.cluster = cluster
        # NEW: replies from children for each operation, as {childId: value}
        self.replies = {"COUNT": {}, "TOPOLOGY": {}}

    # This method is automatically invoked when a message arrives.
    def receiveMessage(self, fromId, message):  # NEW
        # a request comes from the parent,
        if message in ("count", "topology"):
            self.handleRequest(message.upper())
        # a response comes from a child
        elif message.startswith(("COUNT:", "TOPOLOGY:")):
            # 1 is maxsplit: it splits only at the first :
            kind, value = message.split(":", 1)
            self.handleResponse(kind, fromId, value)
        else:
            raise ValueError(f"Unknown message format: {message}")

    def handleRequest(self, kind):  # NEW
        self.replies[kind] = {}
        # answer right away if leaf
        if not self.childIds:
            self.finish(kind)
        # Ask all children
        for childId in self.childIds:
            self.cluster.sendAsyncMessage(childId, kind.lower(), self.id)

    def handleResponse(self, kind, fromId, value):  # NEW
        # store a child's answer
        self.replies[kind][fromId] = value
        # once every child has answered, finish
        if len(self.replies[kind]) == len(self.childIds):
            self.finish(kind)

    # combine children's answers, then send to parent (or print if root)
    def finish(self, kind):  # NEW
        replies = self.replies[kind]

        if kind == "COUNT":
            label = "Total nodes"
            result = 1 + sum(int(replies[c]) for c in self.childIds)
        else:
            label = "Cluster topology"
            if self.childIds:
                # loop over childIds (not replies) to keep the original order
                children = ",".join(replies[c] for c in self.childIds)
                result = f"{self.id}({children})"
            else:
                result = str(self.id)

        if self.parentId == -1:
            print(f"{label}: {result}")
        else:
            self.cluster.sendAsyncMessage(self.parentId, f"{kind}:{result}", self.id)


class Cluster:
    def __init__(self, rootId):
        self.nodes = {}
        self.rootId = rootId

    def addNode(self, id, parentId, childIds):
        self.nodes[id] = Node(id, parentId, childIds, self)

    def sendAsyncMessage(self, targetId, message, fromId):
        """
        Provided API to simulate the process of sending a message to a target node
        asynchronously.
        """
        targetNode = self.nodes.get(targetId)
        if targetNode is not None:
            targetNode.receiveMessage(fromId, message)

    @staticmethod
    def main():
        Cluster.test1()
        Cluster.test2()
        Cluster.test3()
        Cluster.test4()

    @staticmethod
    def test1():
        print("================= Test 1 ===================")
        # Cluster topology:
        #
        #        1
        #      /   \
        #     2     3
        #    /     / \
        #   4     5   6
        #               \
        #                7
        cluster = Cluster(1)
        cluster.addNode(1, -1, [2, 3])
        cluster.addNode(2, 1, [4])
        cluster.addNode(3, 1, [5, 6])
        cluster.addNode(4, 2, [])
        cluster.addNode(5, 3, [])
        cluster.addNode(6, 3, [7])
        cluster.addNode(7, 6, [])

        print("--- Triggering Node Count ---")
        cluster.sendAsyncMessage(cluster.rootId, "count", -1)
        # Expected: 8

        print("\n--- Triggering Topology Reconstruction ---")
        cluster.sendAsyncMessage(cluster.rootId, "topology", -1)
        # Expected: "1(2(4),3(5,6(7)))"

    @staticmethod
    def test2():
        print("\n================= Test 2 ===================")
        # Cluster topology:
        #               1
        #          /    |    \
        #        2      3      4
        #      /  \     |   /  |  \
        #     5    6    7  8   9  10
        #    /          |      |
        #   11          12     13
        #                     /  \
        #                   14    15
        cluster = Cluster(1)
        cluster.addNode(1, -1, [2, 3, 4])
        cluster.addNode(2, 1, [5, 6])
        cluster.addNode(3, 1, [7])
        cluster.addNode(4, 1, [8, 9, 10])
        cluster.addNode(5, 2, [11])
        cluster.addNode(6, 2, [])
        cluster.addNode(7, 3, [12])
        cluster.addNode(8, 4, [])
        cluster.addNode(9, 4, [13])
        cluster.addNode(10, 4, [])
        cluster.addNode(11, 5, [])
        cluster.addNode(12, 7, [])
        cluster.addNode(13, 9, [14, 15])
        cluster.addNode(14, 13, [])
        cluster.addNode(15, 13, [])

        print("--- Triggering Node Count ---")
        cluster.sendAsyncMessage(cluster.rootId, "count", -1)
        # Expected: 15

        print("\n--- Triggering Topology Reconstruction ---")
        cluster.sendAsyncMessage(cluster.rootId, "topology", -1)
        # Expected: "1(2(5(11),6),3(7(12)),4(8,9(13(14,15)),10))"

    @staticmethod
    def test3():
        print("\n================= Test 3 ===================")
        # Cluster topology: Single node (100)
        cluster = Cluster(100)
        cluster.addNode(100, -1, [])

        print("--- Triggering Node Count ---")
        cluster.sendAsyncMessage(cluster.rootId, "count", -1)
        # Expected: 1

        print("\n--- Triggering Topology Reconstruction ---")
        cluster.sendAsyncMessage(cluster.rootId, "topology", -1)
        # Expected: "100"

    @staticmethod
    def test4():
        print("\n================= Test 4 ===================")
        # Cluster topology:
        # 10 -> 20 -> 30 -> 40 -> 50
        cluster = Cluster(10)
        cluster.addNode(10, -1, [20])
        cluster.addNode(20, 10, [30])
        cluster.addNode(30, 20, [40])
        cluster.addNode(40, 30, [50])
        cluster.addNode(50, 40, [])

        print("--- Triggering Node Count ---")
        cluster.sendAsyncMessage(cluster.rootId, "count", -1)
        # Expected: 5

        print("\n--- Triggering Topology Reconstruction ---")
        cluster.sendAsyncMessage(cluster.rootId, "topology", -1)
        # Expected: "10(20(30(40(50))))"


if __name__ == "__main__":
    Cluster.main()

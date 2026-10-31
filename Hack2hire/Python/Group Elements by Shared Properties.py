# https://www.hack2hire.com/question-bank/companies/google/coding-questions/678969df11318cc872dd83e9/practice?questionId=67896bfb11318cc872dd83ea

from typing import List
from collections import defaultdict


class UnionFind:
    def __init__(self, size):
        self.root = [i for i in range(size)]
        # Use a rank array to record the height of each vertex,
        # i.e., the "rank" of each vertex.
        # The initial "rank" of each vertex is 1, because each of them is
        # a standalone vertex with no connection to other vertices.
        self.rank = [1] * size

    # Path compression.
    def find(self, x):
        if x == self.root[x]:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]

    # Union by rank
    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] > self.rank[rootY]:
                self.root[rootY] = rootX
            elif self.rank[rootX] < self.rank[rootY]:
                self.root[rootX] = rootY
            else:
                self.root[rootY] = rootX
                self.rank[rootX] += 1

    def connected(self, x, y):
        return self.find(x) == self.find(y)


class Solution:
    def findDuplicates(self, data: List[List[str]]) -> List[List[str]]:
        # Example:
        # data = [
        #   ["id1", "p1", "p2"],  # Index 0
        #   ["id2", "p1", "p3"],  # Index 1 (shares "p1" with Index 0)
        #   ["id3", "p4", "p5"]   # Index 2 (no shared properties)
        # ]

        n = len(data)
        uf = UnionFind(n)

        # property -> index of the first element that had this property
        first_owner = {}
        for i, row in enumerate(data):
            for prop in row[1:]:
                if prop in first_owner:
                    uf.union(i, first_owner[prop])
                else:
                    first_owner[prop] = i
        # first_owner = {"p1": 0, "p2": 0, "p3": 1, "p4": 2, "p5": 2}

        # Group IDs by their component root
        groups = defaultdict(list)
        for i, row in enumerate(data):
            groups[uf.find(i)].append(row[0])
        # groups = {0: ["id1", "id2"], 2: ["id3"]}

        return list(groups.values())  # [["id1", "id2"], ["id3"]]

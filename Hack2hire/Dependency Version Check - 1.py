# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6913fa95fa8a311e42671e68/practice?questionId=69141530fa8a311e42671e8f

from typing import List, Set

# External API that checks if a version supports a specific feature.
# You should NOT directly access the supported versions set.
class VersionChecker:
    def __init__(self, supportedVersions: Set[str]):
        self.supportedVersions = supportedVersions
        self.callCount = 0

    def isSupported(self, version: str) -> bool:
        self.callCount += 1
        return version in self.supportedVersions

    def getCallCount(self) -> int:
        return self.callCount


# Running Example (Test 1):
#   supported = {         "1.0.1", "1.0.2", "1.0.3", "1.1.0", "2.0.0"}
#   versions  = index: 0        1        2        3        4        5
#               ["1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.1.0", "2.0.0"]
#   answer    = "1.0.1" (index 1)
class Solution:
    def __init__(self, checker: VersionChecker):
        self.checker = checker

    def findEarliestSupported(self, versions: List[str]) -> str:
        l, r = 0, len(versions) - 1           # l = 0, r = 5

        # Step 1: Find the first MAJOR group with support
        # example: groups = [(0, 4), (5, 5)]  -> "1.x" and "2.x"
        #   check group 0 end ("1.1.0"): supported -> target group is 0
        # result: l, r = 0, 4  (only 1.x versions remain)
        groups = self.groupBy(versions, l, r, "major")
        g = self.firstTrue(len(groups), lambda i: self.isGroupSupported(versions, groups[i]))
        l, r = groups[g]

        # Step 2: Inside that MAJOR group, find the first MINOR group with support
        # example: groups = [(0, 3), (4, 4)]  -> "1.0" and "1.1"
        #   check group 0 end ("1.0.3"): supported -> target group is 0
        # result: l, r = 0, 3  (only 1.0.x versions remain)
        groups = self.groupBy(versions, l, r, "minor")
        g = self.firstTrue(len(groups), lambda i: self.isGroupSupported(versions, groups[i]))
        l, r = groups[g]

        # Step 3: Inside that MINOR group, binary search for the first PATCH
        # example: range is indexes 0..3 ("1.0.0", "1.0.1", "1.0.2", "1.0.3")
        #   check offset 1 ("1.0.1"): supported -> go left
        #   check offset 0 ("1.0.0"): not supported -> go right
        # result: offset = 1, index = 0 + 1 = 1 -> "1.0.1"
        i = l + self.firstTrue(r - l + 1, lambda i: self.checker.isSupported(versions[l + i]))
        return versions[i]

    # A group has support if its LAST version is supported.
    # example: group (0, 4) -> end = 4 -> check versions[4] ("1.1.0")
    def isGroupSupported(self, versions: List[str], group) -> bool:
        start, end = group
        return self.checker.isSupported(versions[end])

    # Extract group prefix
    # example: "1.0.3" -> "1"   for "major"
    #          "1.0.3" -> "1.0" for "minor"
    def getGroupName(self, version: str, level: str) -> str:
        major, minor, patch = version.split(".")
        if level == "major":
            return major
        return major + "." + minor

    # Group consecutive versions that share the same prefix.
    # example: l = 0, r = 5, level = "major"
    #   index: 0    1    2    3    4     5
    #   name:  "1"  "1"  "1"  "1"  "1"   "2"
    #   returns: [(0, 4), (5, 5)]
    def groupBy(self, versions: List[str], l: int, r: int, level: str):
        groups = []
        start = l
        for i in range(l + 1, r + 1):
            if self.getGroupName(versions[i], level) != self.getGroupName(versions[start], level):
                groups.append((start, i - 1))   # save finished group
                start = i
        groups.append((start, r))               # save final group
        return groups

    # Binary search to find the first index in [0, n) where check(i) is True.
    def firstTrue(self, n: int, check) -> int:
        l, r = 0, n
        while l < r:
            m = (l + r) // 2
            if check(m):
                r = m          # m could be the answer, search left half
            else:
                l = m + 1      # m is False, answer is in right half
        return l


def test1():
    print("===== Test 1 =====")
    supported = {"1.0.1", "1.0.2", "1.0.3", "1.1.0", "2.0.0"}
    versions = ["1.0.0", "1.0.1", "1.0.2", "1.0.3", "1.1.0", "2.0.0"]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 1.0.1
    print("Total calls: " + str(checker.getCallCount()))


def test2():
    print("\n===== Test 2 =====")
    supported = {"1.10.17", "1.10.18", "1.10.19", "1.11.1", "2.5.1"}
    versions = [
        "1.10.17",
        "1.10.18",
        "1.10.19",
        "1.11.0",
        "1.11.1",
        "2.0.0",
        "2.4.1",
        "2.4.2",
        "2.5.1",
    ]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 1.10.17
    print("Total calls: " + str(checker.getCallCount()))


def test3():
    print("\n===== Test 3 =====")
    supported = {"5.3.0", "5.3.5", "10.1.9", "15.7.8", "20.5.12"}
    versions = [
        "5.2.1",
        "5.2.3",
        "5.3.0",
        "5.3.5",
        "10.0.8",
        "10.1.2",
        "10.1.9",
        "15.7.3",
        "15.7.8",
        "20.5.12",
    ]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 5.3.0
    print("Total calls: " + str(checker.getCallCount()))


def test4():
    print("\n===== Test 4 =====")
    supported = {"7.2.0", "11.1.2", "11.3.1"}
    versions = [
        "3.1.5",
        "3.1.9",
        "3.2.0",
        "7.0.1",
        "7.0.3",
        "7.2.0",
        "11.0.0",
        "11.0.4",
        "11.1.0",
        "11.1.2",
        "11.3.1",
    ]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 7.2.0
    print("Total calls: " + str(checker.getCallCount()))


def test5():
    print("\n===== Test 5 =====")
    supported = {"30.1.5"}
    versions = ["10.0.0", "10.1.0", "20.0.0", "30.0.0", "30.1.0", "30.1.5"]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 30.1.5
    print("Total calls: " + str(checker.getCallCount()))


def test6():
    print("\n===== Test 6 =====")
    supported = {"1.1.5", "1.1.6", "1.2.1", "2.0.0"}
    versions = ["1.0.0", "1.0.2", "1.1.0", "1.1.5", "1.1.6", "1.2.0", "1.2.1", "2.0.0"]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 1.1.5
    print("Total calls: " + str(checker.getCallCount()))


def test7():
    print("\n===== Test 7 =====")
    supported = {"0.0.0", "0.0.1", "0.1.0", "1.0.0"}
    versions = ["0.0.0", "0.0.1", "0.1.0", "1.0.0"]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 0.0.0
    print("Total calls: " + str(checker.getCallCount()))


def test8():
    print("\n===== Test 8 =====")
    supported = {"7.7.7"}
    versions = ["7.7.7"]

    checker = VersionChecker(supported)
    solution = Solution(checker)
    result = solution.findEarliestSupported(versions)
    print(result)  # Expected: 7.7.7
    print("Total calls: " + str(checker.getCallCount()))


if __name__ == "__main__":
    test1()
    test2()
    test3()
    test4()
    test5()
    test6()
    test7()
    test8()

# https://www.hack2hire.com/question-bank/companies/xai/coding-questions/695ece632e3ae59d53a81ea6/practice?questionId=695ecf112e3ae59d53a81ea7


from typing import List
import heapq
from concurrent.futures import ThreadPoolExecutor


class Segment:
    def __init__(self, value, id, index):
        self.value = value
        self.id = id
        self.index = index

    def __lt__(self, other):
        return self.value < other.value


class Solution:
    def multiThreadSort(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        if n == 0:
            return []

        # Split into k nearly equal chunks (first `n % k` chunks get one extra)
        size, rem = divmod(n, k)
        chunks, start = [], 0
        for i in range(k):
            end = start + size + (1 if i < rem else 0)
            chunks.append(nums[start:end])
            start = end

        # Sort each chunk in parallel (exceptions propagate via map)
        with ThreadPoolExecutor(max_workers=k) as executor:
            sorted_chunks = list(executor.map(sorted, chunks))

        # K-way merge
        return list(heapq.merge(*sorted_chunks))


def test1():
    print("===== Test 1 =====")

    solution = Solution()
    nums = [5, 2, 3, 1, 4]
    result = solution.multiThreadSort(nums, 2)
    print(result)  # Expected: [1, 2, 3, 4, 5]


def test2():
    print("\n ===== Test 2 =====")

    solution = Solution()
    nums = [-5, 3, -1, 3, 0, -5, 7, 2]
    result = solution.multiThreadSort(nums, 1)
    print(result)  # Expected: [-5, -5, -1, 0, 2, 3, 3, 7]


def test3():
    print("\n ===== Test 3 =====")

    solution = Solution()
    nums = [
        42,
        -17,
        33,
        8,
        -99,
        56,
        0,
        23,
        -42,
        71,
        19,
        -5,
        88,
        64,
        -31,
        15,
        99,
        -8,
        3,
        50,
        -60,
        77,
        12,
        -23,
        45,
        6,
        -71,
        38,
        91,
        -14,
    ]
    result = solution.multiThreadSort(nums, 10)
    print(result)
    # Expected: [-99, -71, -60, -42, -31, -23, -17, -14, -8, -5, 0, 3, 6, 8, 12,
    # 15, 19, 23, 33, 38, 42, 45, 50, 56, 64, 71, 77, 88, 91, 99]


if __name__ == "__main__":
    test1()
    test2()
    test3()

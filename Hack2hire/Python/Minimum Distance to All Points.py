# https://www.hack2hire.com/question-bank/questions/coding-questions/688cdeffb6c09ad9a4fcc2cb/practice?questionId=688cdf12b6c09ad9a4fcc2cc&collectionKey=hack2hire-50-picks

from typing import List

class Solution:
    def findMinDistancePoint(self, nums: List[int]) -> List[int]:
        nums = sorted(nums)
        m = nums[(len(nums) - 1) // 2]  # lower median
        total = sum(abs(num - m) for num in nums)
        return [m, total]

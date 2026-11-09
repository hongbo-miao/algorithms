# https://www.hack2hire.com/question-bank/questions/coding-questions/68d833adae12841706c1fc57/practice?questionId=68d833b5ae12841706c1fc58&collectionKey=hack2hire-50-picks


class Solution:
    def collatzSteps(self, n: int) -> int:
        steps = 0
        while n != 1:
            if n % 2 == 0:
                n //= 2
            else:
                n = 3 * n + 1
            steps += 1
        return steps

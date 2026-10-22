# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c3a5eaa2b26b0b64b39e5

from typing import List

class BankingSystem:
    def __init__(self):
        self.balance = {}  # accountId -> balance

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        if accountId in self.balance:
            return False
        self.balance[accountId] = 0
        return True

    def deposit(self, timestamp: int, accountId: str, amount: int) -> int:
        if accountId not in self.balance:
            return -1
        self.balance[accountId] += amount
        return self.balance[accountId]

    def transfer(
        self, timestamp: int, sourceAccountId: str, targetAccountId: str, amount: int
    ) -> int:
        if (
            sourceAccountId == targetAccountId
            or sourceAccountId not in self.balance
            or targetAccountId not in self.balance
            or self.balance[sourceAccountId] < amount
        ):
            return -1

        self.balance[sourceAccountId] -= amount
        self.balance[targetAccountId] += amount
        return self.balance[sourceAccountId]

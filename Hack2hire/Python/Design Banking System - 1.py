# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c4741aa2b26b0b64b39ee

from typing import List

class BankingSystem:
    def __init__(self):
        self.balance = {}  # accountId -> balance
        self.spent = {}  # accountId -> total outgoing                      # NEW

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        if accountId in self.balance:
            return False
        self.balance[accountId] = 0
        self.spent[accountId] = 0  # NEW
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
        self.spent[sourceAccountId] += amount  # NEW
        return self.balance[sourceAccountId]

    def topSpenders(self, timestamp: int, n: int) -> List[str]:  # NEW
        ranked = sorted(self.spent.items(), key=lambda kv: (-kv[1], kv[0]))
        return [f"{accountId}({total})" for accountId, total in ranked[:n]]

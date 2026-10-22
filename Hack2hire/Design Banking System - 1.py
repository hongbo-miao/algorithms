# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c4741aa2b26b0b64b39ee

from typing import List

class BankingSystem:
    def __init__(self):
        self.accounts = {}  # accountId -> balance
        self.spent = {}  # accountId -> total outgoing

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        if accountId in self.accounts:
            return False
        self.accounts[accountId] = 0
        self.spent[accountId] = 0
        return True

    def deposit(self, timestamp: int, accountId: str, amount: int) -> int:
        if accountId not in self.accounts:
            return -1
        self.accounts[accountId] += amount
        return self.accounts[accountId]

    def transfer(
        self, timestamp: int, sourceAccountId: str, targetAccountId: str, amount: int
    ) -> int:
        if (
            sourceAccountId == targetAccountId
            or sourceAccountId not in self.accounts
            or targetAccountId not in self.accounts
            or self.accounts[sourceAccountId] < amount
        ):
            return -1

        self.accounts[sourceAccountId] -= amount
        self.accounts[targetAccountId] += amount
        self.spent[sourceAccountId] += amount
        return self.accounts[sourceAccountId]

    def topSpenders(self, timestamp: int, n: int) -> List[str]:
        ranked = sorted(self.spent.items(), key=lambda kv: (-kv[1], kv[0]))
        return [f"{accountId}({total})" for accountId, total in ranked[:n]]

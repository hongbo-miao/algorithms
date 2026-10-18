# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c3a5eaa2b26b0b64b39e5

from typing import List, Optional

class BankingSystem:
    def __init__(self, ):
        # TODO: Initialize BankingSystem
        self.accounts = {}  # Map to store account balances

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        # TODO: Implement createAccount logic
        if accountId in self.accounts:
            return False

        self.accounts[accountId] = 0
        return True

    def deposit(self, timestamp: int, accountId: str, amount: int) -> int:
        # TODO: Implement deposit logic
        if accountId not in self.accounts:
            return -1

        newBalance = self.accounts[accountId] + amount
        self.accounts[accountId] = newBalance
        return newBalance

    def transfer(self, timestamp: int, sourceAccountId: str, targetAccountId: str, amount: int) -> int:
        # TODO: Implement transfer logic
        # Check if both accounts exist and are not the same
        if (sourceAccountId not in self.accounts or targetAccountId not in self.accounts
                or sourceAccountId == targetAccountId):
            return -1

        # Check if the source account has enough balance
        sourceBalance = self.accounts[sourceAccountId]
        if sourceBalance < amount:
            return -1

        self.accounts[sourceAccountId] = sourceBalance - amount
        self.accounts[targetAccountId] = self.accounts[targetAccountId] + amount
        return self.accounts[sourceAccountId]
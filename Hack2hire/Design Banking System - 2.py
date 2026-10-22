# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c4e56024483ac76db8c9b

from typing import List

DAY_MS = 86_400_000


class BankingSystem:
    def __init__(self):
        self.balance = {}   # accountId -> balance
        self.spent = {}      # accountId -> total outgoing
        self.payments = {}   # paymentId -> [accountId, dueTime, cashback, paid]    # NEW

    def _settleCashback(self, timestamp: int) -> None:                             # NEW
        for payment in self.payments.values():
            accountId, dueTime, cashback, paid = payment
            if not paid and dueTime <= timestamp:
                self.balance[accountId] += cashback
                payment[3] = True

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        if accountId in self.balance:
            return False
        self.balance[accountId] = 0
        self.spent[accountId] = 0
        return True

    def deposit(self, timestamp: int, accountId: str, amount: int) -> int:
        self._settleCashback(timestamp)                                            # NEW
        if accountId not in self.balance:
            return -1
        self.balance[accountId] += amount
        return self.balance[accountId]

    def transfer(self, timestamp: int, sourceAccountId: str, targetAccountId: str, amount: int) -> int:
        self._settleCashback(timestamp)                                            # NEW
        if (sourceAccountId == targetAccountId
                or sourceAccountId not in self.balance
                or targetAccountId not in self.balance
                or self.balance[sourceAccountId] < amount):
            return -1

        self.balance[sourceAccountId] -= amount
        self.balance[targetAccountId] += amount
        self.spent[sourceAccountId] += amount
        return self.balance[sourceAccountId]

    def topSpenders(self, timestamp: int, n: int) -> List[str]:
        self._settleCashback(timestamp)                                            # NEW
        ranked = sorted(self.spent.items(), key=lambda kv: (-kv[1], kv[0]))
        return [f"{accountId}({total})" for accountId, total in ranked[:n]]

    def pay(self, timestamp: int, accountId: str, amount: int) -> str:             # NEW
        self._settleCashback(timestamp)
        if accountId not in self.balance or self.balance[accountId] < amount:
            return ""

        self.balance[accountId] -= amount
        self.spent[accountId] += amount

        paymentId = f"payment{len(self.payments) + 1}"
        self.payments[paymentId] = [accountId, timestamp + DAY_MS, amount * 2 // 100, False]
        return paymentId

    def getPaymentStatus(self, timestamp: int, accountId: str, paymentId: str) -> str:  # NEW
        self._settleCashback(timestamp)
        payment = self.payments.get(paymentId)
        if payment is None or payment[0] != accountId:
            return ""
        return "CASHBACK_RECEIVED" if payment[3] else "IN_PROGRESS"
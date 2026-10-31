# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/687c23f9aa2b26b0b64b39d4/practice?questionId=687c4e56024483ac76db8c9b

from typing import List

DAY_MS = 86_400_000


class BankingSystem:
    def __init__(self):
        self.balance = {}  # accountId -> balance
        self.spent = {}  # accountId -> total outgoing
        self.payments = {}  # paymentId -> [accountId, dueTime, cashback, paid]
        self.history = {}  # accountId -> [(time, balance), ...]          # NEW
        self.mergedAt = {}  # accountId -> time it was merged away        # NEW

    def _record(self, time: int, accountId: str) -> None:  # NEW
        self.history[accountId].append((time, self.balance[accountId]))

    def _settleCashback(self, timestamp: int) -> None:
        for payment in self.payments.values():
            accountId, dueTime, cashback, paid = payment
            if not paid and timestamp >= dueTime:
                self.balance[accountId] += cashback
                payment[3] = True
                self._record(dueTime, accountId)  # NEW

    def createAccount(self, timestamp: int, accountId: str) -> bool:
        if accountId in self.balance:
            return False
        self.balance[accountId] = 0
        self.spent[accountId] = 0
        self.history[accountId] = []  # NEW
        self._record(timestamp, accountId)  # NEW
        return True

    def deposit(self, timestamp: int, accountId: str, amount: int) -> int:
        self._settleCashback(timestamp)
        if accountId not in self.balance:
            return -1
        self.balance[accountId] += amount
        self._record(timestamp, accountId)  # NEW
        return self.balance[accountId]

    def transfer(
        self, timestamp: int, sourceAccountId: str, targetAccountId: str, amount: int
    ) -> int:
        self._settleCashback(timestamp)
        if (
            sourceAccountId == targetAccountId
            or sourceAccountId not in self.balance
            or targetAccountId not in self.balance
            or self.balance[sourceAccountId] < amount
        ):
            return -1

        self.balance[sourceAccountId] -= amount
        self.balance[targetAccountId] += amount
        self.spent[sourceAccountId] += amount
        self._record(timestamp, sourceAccountId)  # NEW
        self._record(timestamp, targetAccountId)  # NEW
        return self.balance[sourceAccountId]

    def topSpenders(self, timestamp: int, n: int) -> List[str]:
        self._settleCashback(timestamp)
        ranked = sorted(self.spent.items(), key=lambda kv: (-kv[1], kv[0]))
        return [f"{accountId}({total})" for accountId, total in ranked[:n]]

    def pay(self, timestamp: int, accountId: str, amount: int) -> str:
        self._settleCashback(timestamp)
        if accountId not in self.balance or self.balance[accountId] < amount:
            return ""

        self.balance[accountId] -= amount
        self.spent[accountId] += amount
        self._record(timestamp, accountId)  # NEW

        paymentId = f"payment{len(self.payments) + 1}"
        self.payments[paymentId] = [
            accountId,
            timestamp + DAY_MS,
            amount * 2 // 100,
            False,
        ]
        return paymentId

    def getPaymentStatus(self, timestamp: int, accountId: str, paymentId: str) -> str:
        self._settleCashback(timestamp)
        payment = self.payments.get(paymentId)
        if payment is None or payment[0] != accountId:
            return ""
        return "CASHBACK_RECEIVED" if payment[3] else "IN_PROGRESS"

    def mergeAccounts(  # NEW
        self, timestamp: int, accountId1: str, accountId2: str
    ) -> bool:
        self._settleCashback(timestamp)
        if (
            accountId1 == accountId2
            or accountId1 not in self.balance
            or accountId2 not in self.balance
        ):
            return False

        self.balance[accountId1] += self.balance.pop(accountId2)
        self.spent[accountId1] += self.spent.pop(accountId2)
        for payment in self.payments.values():
            if payment[0] == accountId2:
                payment[0] = accountId1  # pending cashback now goes to account1
        self.mergedAt[accountId2] = timestamp
        self._record(timestamp, accountId1)
        return True

    def getBalance(self, timestamp: int, accountId: str, timeAt: int) -> int:  # NEW
        # 1. Settle all pending cashbacks up to the current operation timestamp
        self._settleCashback(timestamp)
        history = self.history.get(accountId)

        # 2. Return -1 if account history doesn't exist or timeAt is before account creation
        if not history or timeAt < history[0][0]:
            return -1

        # 3. Return -1 if the account was merged away at or before timeAt
        if timeAt >= self.mergedAt.get(accountId, float("inf")):
            return -1

        # 4. Search backwards to find the latest balance snapshot on or before timeAt
        for time, balance in reversed(history):
            if time <= timeAt:
                return balance

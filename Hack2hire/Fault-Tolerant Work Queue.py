# https://www.hack2hire.com/question-bank/companies/openai/coding-questions/6ab327fde74ebb7457a3f0f4/practice?questionId=6ab32819e74ebb7457a3f0f5

from typing import List, Optional

class WorkQueue:
    def __init__(self, taskIds: List[int], leaseDuration: int, maxAttempts: int):
        # TODO: Initialize WorkQueue

    def reserve(self, now: int) -> List[int]:
        # TODO: Implement reserve logic

    def complete(self, taskId: int, reservationToken: int, now: int) -> bool:
        # TODO: Implement complete logic

    def fail(self, taskId: int, reservationToken: int, now: int) -> bool:
        # TODO: Implement fail logic

    def getDeadLetterTaskIds(self, now: int) -> List[int]:
        # TODO: Implement getDeadLetterTaskIds logic

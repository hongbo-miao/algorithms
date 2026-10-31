# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/68a4bbdfc11d63d6052ea306/practice?questionId=68a4bbecc11d63d6052ea307

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class Worker:
    position: str
    compensation: int
    enter_time: Optional[int] = None  # None means not in office
    total_work_time: int = 0


class OfficeManager:
    def __init__(self):
        self.workers: Dict[str, Worker] = {}

    def addWorker(self, workerId: str, position: str, compensation: int) -> bool:
        if workerId in self.workers:
            return False
        self.workers[workerId] = Worker(position, compensation)
        return True

    def registerWorker(self, workerId: str, timestamp: int) -> str:
        worker = self.workers.get(workerId)
        if worker is None:
            return "invalid_request"

        if worker.enter_time is None:  # entering
            worker.enter_time = timestamp
        else:  # leaving
            worker.total_work_time += timestamp - worker.enter_time
            worker.enter_time = None
        return "registered"

    def get(self, workerId: str) -> int:
        worker = self.workers.get(workerId)
        return -1 if worker is None else worker.total_work_time

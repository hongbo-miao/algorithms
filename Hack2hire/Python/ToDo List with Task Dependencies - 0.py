# https://www.hack2hire.com/question-bank/companies/perplexity/coding-questions/69dd6cf295e80ae213e5b880/practice?questionId=69dd8c3595e80ae213e5b9c7

from dataclasses import dataclass, field
from typing import List


@dataclass
class Task:
    id: str
    description: str
    status: str
    parents: List[str] = field(default_factory=list)   # tasks this one depends on
    children: List[str] = field(default_factory=list)  # tasks that depend on this one


class ToDoList:
    def __init__(self):
        self.tasks = {}  # taskId -> Task

    def add(self, taskId: str, description: str, status: str) -> None:
        self.tasks[taskId] = Task(taskId, description, status)

    def get(self, taskId: str) -> List[str]:
        t = self.tasks.get(taskId)
        if t is None:
            return []
        return [t.id, t.description, t.status, *t.parents]

    def updateStatus(self, taskId: str, newStatus: str) -> None:
        if taskId in self.tasks:
            self.tasks[taskId].status = newStatus

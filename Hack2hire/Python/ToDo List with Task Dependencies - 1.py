# https://www.hack2hire.com/question-bank/companies/perplexity/coding-questions/69dd6cf295e80ae213e5b880/practice?questionId=69dd8d2795e80ae213e5b9cf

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

    def add(self, taskId: str, description: str, status: str, dependencies: List[str]) -> None:
        # If any parent hasn't succeeded yet, the task starts out BLOCKED
        if any(self.tasks[p].status != "SUCCEEDED" for p in dependencies):
            status = "BLOCKED"
        self.tasks[taskId] = Task(taskId, description, status, dependencies)
        # Register this task as a child of each of its parents
        for p in dependencies:
            self.tasks[p].children.append(taskId)

    def get(self, taskId: str) -> List[str]:
        t = self.tasks.get(taskId)
        if t is None:
            return []
        return [t.id, t.description, t.status, *t.parents]
    
    def updateStatus(self, taskId: str, newStatus: str) -> None:
        if taskId not in self.tasks:
            return
        self.tasks[taskId].status = newStatus
        if newStatus == "SUCCEEDED":
            self._unblock_children(taskId)
        elif newStatus == "FAILED":
            self._fail_children(taskId)

    def _unblock_children(self, taskId: str) -> None:
        """Move direct children from BLOCKED to READY once all their parents have succeeded."""
        for child_id in self.tasks[taskId].children:
            child = self.tasks[child_id]
            all_parents_done = all(self.tasks[p].status == "SUCCEEDED" for p in child.parents)
            if child.status == "BLOCKED" and all_parents_done:
                child.status = "READY"
                
    def _fail_children(self, taskId: str) -> None:
        """Fail every child of taskId, then recursively fail their children."""
        for child_id in self.tasks[taskId].children:
            child = self.tasks[child_id]
            
            # Skip children that are already FAILED.
            # In a diamond (A -> B -> D and A -> C -> D), D is reached twice:
            # once via B and once via C. The first visit marks D FAILED and
            # fails everything below it. On the second visit D is already
            # FAILED, so we stop here instead of repeating all that work.
            if child.status == "FAILED":
                continue
            child.status = "FAILED"
            self._fail_children(child_id)  # now fail this child's own children

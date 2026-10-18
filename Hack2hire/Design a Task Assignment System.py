# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69efc8e696981f58ae1f6d73/practice?questionId=69efc8ea96981f58ae1f6d74


class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def addTask(self, timestamp: int, name: str, priority: int) -> str:
        task_id = f"taskId{self.next_id}"
        self.next_id += 1
        self.tasks[task_id] = {"name": name, "priority": priority}
        return task_id

    def updateTask(self, timestamp: int, taskId: str, name: str, priority: int) -> bool:
        if taskId not in self.tasks:
            return False
        self.tasks[taskId] = {"name": name, "priority": priority}
        return True

    def getTask(self, timestamp: int, taskId: str) -> str:
        task = self.tasks.get(taskId)
        if task is None:
            return ""
        return f"name:{task['name']}, priority:{task['priority']}"


# 1. Efficient Search by Name or Priority
from collections import defaultdict
from bisect import bisect_left, bisect_right, insort
from typing import List

class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1
        self.name_index = defaultdict(set)       # name -> task ids
        self.priority_index = defaultdict(set)   # priority -> task ids
        self.sorted_priorities = []              # sorted distinct priorities (for range queries)

    # ---- index helpers ----
    def _index_add(self, task_id: str, name: str, priority: int) -> None:
        self.name_index[name].add(task_id)
        if not self.priority_index[priority]:    # first task with this priority
            insort(self.sorted_priorities, priority)
        self.priority_index[priority].add(task_id)

    def _index_remove(self, task_id: str, name: str, priority: int) -> None:
        self.name_index[name].discard(task_id)
        if not self.name_index[name]:
            del self.name_index[name]
        self.priority_index[priority].discard(task_id)
        if not self.priority_index[priority]:
            del self.priority_index[priority]
            i = bisect_left(self.sorted_priorities, priority)
            self.sorted_priorities.pop(i)

    @staticmethod
    def _by_id(ids) -> List[str]:
        return sorted(ids, key=lambda t: int(t[len("taskId"):]))

    # ---- original API ----
    def addTask(self, timestamp: int, name: str, priority: int) -> str:
        task_id = f"taskId{self.next_id}"
        self.next_id += 1
        self.tasks[task_id] = {"name": name, "priority": priority}
        self._index_add(task_id, name, priority)
        return task_id

    def updateTask(self, timestamp: int, taskId: str, name: str, priority: int) -> bool:
        task = self.tasks.get(taskId)
        if task is None:
            return False
        self._index_remove(taskId, task["name"], task["priority"])
        self.tasks[taskId] = {"name": name, "priority": priority}
        self._index_add(taskId, name, priority)
        return True

    def getTask(self, timestamp: int, taskId: str) -> str:
        task = self.tasks.get(taskId)
        if task is None:
            return ""
        return f"name:{task['name']}, priority:{task['priority']}"

    # ---- new search API ----
    def searchByName(self, timestamp: int, name: str) -> List[str]:
        return self._by_id(self.name_index.get(name, ()))

    def searchByPriority(self, timestamp: int, priority: int) -> List[str]:
        return self._by_id(self.priority_index.get(priority, ()))

    def searchByPriorityRange(self, timestamp: int, low: int, high: int) -> List[str]:
        lo = bisect_left(self.sorted_priorities, low)
        hi = bisect_right(self.sorted_priorities, high)
        result = set()
        for p in self.sorted_priorities[lo:hi]:
            result |= self.priority_index[p]
        return self._by_id(result)

# When adding or updating a task, update the corresponding indexes. When deleting a task, remove its IDs from the indexes.

# | Operation          | Without Index | With Index   |
# |--------------------|---------------|--------------|
# | Add task           | O(1) average  | O(1) average |
# | Get by ID          | O(1) average  | O(1) average |
# | Search by name     | O(n)          | O(k)         |
# | Search by priority | O(n)          | O(k)         |

# Here, `n` is the total number of tasks, and `k` is the number of matching tasks.

# 2. Optimize Memory and Persistence
# For millions of tasks:
# - **Reduce memory usage:** Use `dataclass(slots=True)` and integer IDs internally instead of storing formatted string IDs.
# - **Avoid unnecessary indexes:** Maintain only indexes required by actual query patterns.
# - **Use a database:** PostgreSQL provides persistence, indexing, and transaction support.

# Example schema:

# ```sql
# create table tasks (
#     id bigint generated always as identity primary key,
#     name text not null,
#     priority integer not null,
#     created_at timestamptz not null default now(),
#     updated_at timestamptz not null default now(),
#     deleted_at timestamptz
# );

# create index idx_tasks_name on tasks(name);
# create index idx_tasks_priority on tasks(priority);
# ```

# **Recommendation:** Start with PostgreSQL and appropriate indexes. Introduce caching or distributed storage only when measurements justify the additional complexity.

# 3. Ensure Thread Safety
# **Problem:** Concurrent operations can cause inconsistent state, particularly when updating multiple indexes or generating task IDs.
# **Solution:** Use `threading.Lock` to protect operations that modify shared data.

from threading import Lock

class TaskManager:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1
        self.lock = Lock()

    def addTask(self, timestamp: int, name: str, priority: int) -> str:
        with self.lock:
            task_id = f"taskId{self.next_id}"
            self.next_id += 1

            self.tasks[task_id] = {
                "name": name,
                "priority": priority,
            }

            return task_id=

# Apply the same locking strategy to updates, deletions, and searches involving shared indexes.
# For multiple application servers, use **database transactions** instead of relying on process-local locks. Consider optimistic concurrency control to prevent lost updates.

# 4. Support Hard Deletes and Soft Deletes
## Hard Delete
# Permanently remove the task and its index entries.
def deleteTask(self, timestamp: int, taskId: str) -> bool:
    with self.lock:
        task = self.tasks.pop(taskId, None)

        if task is None:
            return False

        # Remove taskId from name and priority indexes.
        return True

## Soft Delete
# Mark the task as deleted instead of removing it.
task["deleted"] = True
# Update `getTask()` and `updateTask()` to reject deleted tasks. Remove deleted tasks from active search indexes, and optionally implement `restoreTask()`.

# For database-backed systems, use a `deleted_at` timestamp:
# ```sql
# update tasks
# set deleted_at = now()
# where id = %s
#   and deleted_at is null;
# ```

# Normal queries should filter out deleted tasks:
# ```sql
# select id, name, priority
# from tasks
# where deleted_at is null;
# ```
# Soft deletes support recovery and auditing, while hard deletes permanently remove records.

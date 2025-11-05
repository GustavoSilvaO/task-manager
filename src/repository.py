from typing import Dict, List, Optional
from .models import Task

class InMemoryTaskRepository:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def create(self, title: str, description: str = '', due_date: str = None) -> Task:
        task = Task(id=self._next_id, title=title, description=description, due_date=due_date)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def list(self) -> List[Task]:
        return list(self._tasks.values())

    def get(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)

    def update(self, task_id: int, **kwargs) -> Optional[Task]:
        task = self._tasks.get(task_id)
        if not task:
            return None
        for k, v in kwargs.items():
            if hasattr(task, k):
                setattr(task, k, v)
        self._tasks[task_id] = task
        return task

    def delete(self, task_id: int) -> bool:
        return self._tasks.pop(task_id, None) is not None

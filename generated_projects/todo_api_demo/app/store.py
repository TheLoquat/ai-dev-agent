from __future__ import annotations

from dataclasses import dataclass, field

from .schemas import Todo, TodoCreate, TodoUpdate


@dataclass
class TodoStore:
    """Small in-memory repository for demo and tests."""

    _todos: dict[int, Todo] = field(default_factory=dict)
    _next_id: int = 1

    def create(self, payload: TodoCreate) -> Todo:
        todo = Todo(
            id=self._next_id,
            title=payload.title,
            description=payload.description,
            completed=False,
        )
        self._todos[todo.id] = todo
        self._next_id += 1
        return todo

    def list(self) -> list[Todo]:
        return list(self._todos.values())

    def get(self, todo_id: int) -> Todo | None:
        return self._todos.get(todo_id)

    def update(self, todo_id: int, payload: TodoUpdate) -> Todo | None:
        existing = self.get(todo_id)
        if existing is None:
            return None
        updated = existing.model_copy(
            update={
                key: value
                for key, value in payload.model_dump(exclude_unset=True).items()
                if value is not None
            }
        )
        self._todos[todo_id] = updated
        return updated

    def complete(self, todo_id: int) -> Todo | None:
        existing = self.get(todo_id)
        if existing is None:
            return None
        updated = existing.model_copy(update={"completed": True})
        self._todos[todo_id] = updated
        return updated

    def delete(self, todo_id: int) -> bool:
        if todo_id not in self._todos:
            return False
        del self._todos[todo_id]
        return True

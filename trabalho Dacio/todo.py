class Task:
    _id_counter = 1

    def __init__(self, name: str, description: str):
        if not name.strip():
            raise ValueError("O nome da tarefa não pode estar vazio.")
        self.id = Task._id_counter
        Task._id_counter += 1
        self.name = name
        self.description = description
        self.status = "em andamento"

    def mark_completed(self):
        if self.status == "concluída":
            return "Tarefa já concluída"
        self.status = "concluída"

    def mark_in_progress(self):
        if self.status == "concluída":
            raise ValueError("Não é possível marcar como em andamento uma tarefa concluída.")
        self.status = "em andamento"


class TodoList:
    def __init__(self):
        self.tasks = {}

    def add_task(self, name: str, description: str):
        task = Task(name, description)
        self.tasks[task.id] = task
        return task

    def get_task(self, task_id: int):
        if task_id not in self.tasks:
            raise KeyError("Tarefa não encontrada.")
        return self.tasks[task_id]

    def mark_completed(self, task_id: int):
        task = self.get_task(task_id)
        return task.mark_completed()

    def mark_in_progress(self, task_id: int):
        task = self.get_task(task_id)
        return task.mark_in_progress()

    def edit_task(self, task_id: int, new_name: str, new_description: str):
        if task_id not in self.tasks:
            raise KeyError("Tarefa não encontrada.")
        task = self.tasks[task_id]
        task.name = new_name
        task.description = new_description

    def delete_task(self, task_id: int):
        if task_id not in self.tasks:
            raise KeyError("Tarefa não encontrada.")
        del self.tasks[task_id]
        return True

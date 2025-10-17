import unittest
from todo import TodoList, Task

class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo = TodoList()

    def test_add_valid_task(self):
        task = self.todo.add_task("Comprar pão", "Ir à padaria")
        self.assertEqual(task.name, "Comprar pão")
        self.assertEqual(task.description, "Ir à padaria")

    def test_add_task_without_name_should_fail(self):
        with self.assertRaises(ValueError):
            self.todo.add_task("", "Sem nome")

    def test_mark_task_as_completed(self):
        task = self.todo.add_task("Lavar o carro", "Com sabão neutro")
        self.todo.mark_completed(task.id)
        self.assertEqual(task.status, "concluída")

    def test_cannot_complete_already_completed_task(self):
        task = self.todo.add_task("Estudar", "Matemática")
        self.todo.mark_completed(task.id)
        result = self.todo.mark_completed(task.id)
        self.assertEqual(result, "Tarefa já concluída")

    def test_mark_task_in_progress(self):
        task = self.todo.add_task("Arrumar quarto", "Organizar")
        self.todo.mark_in_progress(task.id)
        self.assertEqual(task.status, "em andamento")

    def test_cannot_mark_in_progress_if_completed(self):
        task = self.todo.add_task("Ler livro", "Capítulo 1")
        self.todo.mark_completed(task.id)
        with self.assertRaises(ValueError):
            self.todo.mark_in_progress(task.id)

    def test_edit_task_success(self):
        task = self.todo.add_task("Cozinhar", "Macarrão")
        self.todo.edit_task(task.id, "Fazer almoço", "Arroz e feijão")
        self.assertEqual(task.name, "Fazer almoço")
        self.assertEqual(task.description, "Arroz e feijão")

    def test_edit_nonexistent_task(self):
        with self.assertRaises(KeyError):
            self.todo.edit_task(999, "Nada", "Nada")

    def test_delete_task_success(self):
        task = self.todo.add_task("Pagar conta", "Conta de luz")
        result = self.todo.delete_task(task.id)
        self.assertTrue(result)

    def test_delete_nonexistent_task(self):
        with self.assertRaises(KeyError):
            self.todo.delete_task(123)

if __name__ == "__main__":
    unittest.main()

# импортируем функции
import json
import tempfile
import unittest
from pathlib import Path

from analysis import (validate_todos, completion_counts, top_users, leader_completed_tasks, select_tasks, )


def sample_todos():
    return [
        {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
        {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
        {"id": 3, "userId": 10, "title": "Строки", "completed": True},
        {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
        {"id": 5, "userId": 5, "title": "Списки", "completed": True},
    ]


def ids(tasks):
    return [t["id"] for t in tasks]


class TestAnalysis(unittest.TestCase):

    # учебный набор
    def test_validate_ok(self):
        validate_todos(sample_todos())  # не должно быть исключения

    def test_counts_sample(self):
        self.assertEqual(completion_counts(sample_todos()), {5: 2, 10: 2})

    def test_top_users_sample(self):
        self.assertEqual(top_users(completion_counts(sample_todos())), [5, 10])

    def test_leaders_tasks_sample(self):
        leaders = top_users(completion_counts(sample_todos()))
        self.assertEqual(ids(leader_completed_tasks(sample_todos(), leaders)),
                         [1, 3, 4, 5])

    # пусто и «все не выполнены»
    def test_empty(self):
        self.assertEqual(completion_counts([]), {})
        self.assertEqual(top_users({}), [])
        self.assertEqual(leader_completed_tasks([], []), [])
        self.assertEqual(select_tasks([], 5, 2), [])

    def test_all_incomplete(self):
        todos = [{"id": 1, "userId": 5, "title": "A", "completed": False}]
        counts = completion_counts(todos)
        self.assertEqual(counts, {5: 0})
        self.assertEqual(top_users(counts), [])
        self.assertEqual(leader_completed_tasks(todos, []), [])
        self.assertEqual(select_tasks(todos, 5, 2), [todos[0]])

    # один лидер
    def test_single_leader(self):
        todos = sample_todos() + [{"id": 6, "userId": 5, "title": "Доп", "completed": True}]
        self.assertEqual(top_users(completion_counts(todos)), [5])

    # индивидуальный ввариант 5
    def test_select_variant5(self):
        self.assertEqual(ids(select_tasks(sample_todos(), 5, 2)), [1, 2])

    def test_select_boundary_equal(self):
        self.assertEqual(ids(select_tasks(sample_todos(), 5, 1)), [1])
        self.assertEqual(ids(select_tasks(sample_todos(), 5, 2)), [1, 2])

    def test_select_unknown_user(self):
        self.assertEqual(select_tasks(sample_todos(), 999, 2), [])

    def test_select_nonempty_no_matches(self):
        self.assertEqual(select_tasks(sample_todos(), 10, 1), [])

    def test_select_requires_threshold(self):
        with self.assertRaises(ValueError):
            select_tasks(sample_todos(), 5)  # без порога вариант 5 не работает

    # ошибки структуры
    def test_validate_root_object(self):
        with self.assertRaises(ValueError):
            validate_todos({"id": 1})

    def test_validate_duplicate_id(self):
        data = sample_todos()
        data.append({"id": 1, "userId": 7, "title": "X", "completed": False})
        with self.assertRaises(ValueError):
            validate_todos(data)

    def test_validate_missing_userId(self):
        with self.assertRaises(ValueError):
            validate_todos([{"id": 1, "title": "X", "completed": False}])

    def test_validate_completed_string(self):
        with self.assertRaises(ValueError):
            validate_todos([{"id": 1, "userId": 1, "title": "X", "completed": "false"}])

    def test_validate_id_bool(self):
        with self.assertRaises(ValueError):
            validate_todos([{"id": True, "userId": 1, "title": "X", "completed": False}])

    # запись/чтение JSON
    def test_roundtrip(self):
        selected = select_tasks(sample_todos(), 5, 2)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "selected.json"
            with open(path, "w", encoding="utf-8") as f:
                json.dump(selected, f, ensure_ascii=False, indent=2)
            with open(path, encoding="utf-8") as f:
                restored = json.load(f)
        self.assertEqual(restored, selected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
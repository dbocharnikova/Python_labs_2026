# импортируем функции
import unittest

import logic


class TestLogic(unittest.TestCase):

    def test_empty_statistics(self):
        s = logic.statistics([])
        self.assertEqual(s["total"], 0)
        self.assertEqual(s["completed"], 0)
        self.assertEqual(s["pending"], 0)
        self.assertEqual(s["total_amount"], 0)
        self.assertEqual(s["by_category"], {})

    def test_add_and_statistics(self):
        records = []
        logic.add_record(records, "  Гаммы  ", "гитара", 20)
        logic.add_record(records, "Вокал", "вокал", 15)

        # strip сработал, id назначены по порядку
        self.assertEqual(records[0]["title"], "Гаммы")
        self.assertEqual(records[0]["id"], 1)
        self.assertEqual(records[1]["id"], 2)

        logic.set_completed(records, 2, True)
        s = logic.statistics(records)
        self.assertEqual(s["total"], 2)
        self.assertEqual(s["completed"], 1)
        self.assertEqual(s["pending"], 1)
        self.assertEqual(s["total_amount"], 35)
        self.assertEqual(s["by_category"], {"гитара": 20, "вокал": 15})

    def test_duplicate_titles_allowed(self):
        records = []
        logic.add_record(records, "Гаммы", "гитара", 10)
        logic.add_record(records, "Гаммы", "пианино", 20)
        self.assertEqual(len(records), 2)
        self.assertNotEqual(records[0]["id"], records[1]["id"])

    def test_find_case_insensitive(self):
        records = [{"id": 1, "title": "Python-гаммы", "category": "гитара", "amount": 30, "completed": False}]
        self.assertEqual(len(logic.find_records(records, "PY")), 1)
        self.assertEqual(len(logic.find_records(records, "python")), 1)
        self.assertEqual(len(logic.find_records(records, "")), 0)

    def test_unknown_id(self):
        records = []
        logic.add_record(records, "Гаммы", "гитара", 10)
        self.assertFalse(logic.set_completed(records, 999, True))
        self.assertFalse(logic.delete_record(records, 999))

    def test_validate_strict_types(self):
        # amount=True — bool, а не int — отклонить
        bad = [{"id": 1, "title": "A", "category": "B", "amount": True, "completed": False}]
        ok, _ = logic.validate_records(bad)
        self.assertFalse(ok)

        # completed=1 — int, а не bool — отклонить
        bad = [{"id": 1, "title": "A", "category": "B", "amount": 5, "completed": 1}]
        ok, _ = logic.validate_records(bad)
        self.assertFalse(ok)

        # дубликат id — отклонить
        bad = [
            {"id": 1, "title": "A", "category": "B", "amount": 5, "completed": False},
            {"id": 1, "title": "C", "category": "D", "amount": 5, "completed": False},
        ]
        ok, _ = logic.validate_records(bad)
        self.assertFalse(ok)

    def test_id_after_delete(self):
        records = []
        logic.add_record(records, "A", "x", 1)
        logic.add_record(records, "B", "x", 2)
        logic.delete_record(records, 1)          # удалили id=1
        new_r = logic.add_record(records, "C", "x", 3)
        self.assertEqual(new_r["id"], 3)         # max(2)+1 = 3


if __name__ == "__main__":
    unittest.main()
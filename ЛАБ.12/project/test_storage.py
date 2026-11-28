# импортируем функции
import os
import tempfile
import unittest

import logic
import storage


class TestStorage(unittest.TestCase):

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as tmp:                # TemporaryDirectory() — временная папка, которую Python сам удалит в конце блока with.
            path = os.path.join(tmp, "data.json")

            records = []
            logic.add_record(records, "Гаммы", "гитара", 30)
            logic.set_completed(records, 1, True)

            ok, err = storage.save_records(path, records)
            self.assertTrue(ok)
            self.assertIsNone(err)

            loaded, error, missing = storage.load_records(path)
            self.assertFalse(missing)
            self.assertIsNone(error)
            self.assertEqual(loaded, records)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "none.json")
            records, error, missing = storage.load_records(path)
            self.assertTrue(missing)
            self.assertIsNone(error)
            self.assertEqual(records, [])

    def test_broken_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "data.json")
            with open(path, "w", encoding="utf-8") as f:
                f.write("{not valid json")
            records, error, missing = storage.load_records(path)
            self.assertFalse(missing)
            self.assertIsNotNone(error)
            self.assertIsNone(records)


if __name__ == "__main__":
    unittest.main()
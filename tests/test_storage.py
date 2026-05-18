import os
import tempfile
import unittest

import storage


class StorageTests(unittest.TestCase):
    def setUp(self):
        # create a temp filename and point storage.DB_FILE to it
        fd, name = tempfile.mkstemp()
        os.close(fd)
        # remove it so tests can exercise missing-file behavior
        try:
            os.remove(name)
        except OSError:
            pass
        self._file = name
        self._orig = storage.DB_FILE
        storage.DB_FILE = self._file

    def tearDown(self):
        try:
            os.remove(self._file)
        except OSError:
            pass
        storage.DB_FILE = self._orig

    def test_save_and_load(self):
        data = [{'id': 1, 'amount': 10, 'category': 'test', 'date': '2026-05-04', 'description': ''}]
        storage.save_expenses(data)
        loaded = storage.load_expenses()
        self.assertEqual(loaded, data)

    def test_load_missing_returns_empty(self):
        if os.path.exists(storage.DB_FILE):
            os.remove(storage.DB_FILE)
        self.assertEqual(storage.load_expenses(), [])

    def test_load_corrupted_raises(self):
        with open(storage.DB_FILE, 'w', encoding='utf-8') as f:
            f.write('not json')
        with self.assertRaises(storage.CorruptedDataError):
            storage.load_expenses()


if __name__ == '__main__':
    unittest.main()

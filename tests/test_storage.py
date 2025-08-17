import unittest
from kubeguard_sentinel.storage.sqlite_store import SQLiteFindingStore
class TestStorage(unittest.TestCase):
    def test_empty_store(self):
        store=SQLiteFindingStore(); self.assertEqual(store.count(),0); store.close()

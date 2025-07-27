import unittest
from kubeguard_sentinel.engine.dedupe import deduplicate
from kubeguard_sentinel.models.finding import Finding
class TestDedupe(unittest.TestCase):
    def test_duplicate_rule_asset(self):
        f=Finding("R","low","t","d","a","a","e","r"); self.assertEqual(len(deduplicate([f,f])),1)

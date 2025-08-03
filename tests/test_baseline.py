import unittest
from kubeguard_sentinel.engine.baseline import compare_with_baseline
from kubeguard_sentinel.models.finding import Finding
class TestBaseline(unittest.TestCase):
    def test_new_finding(self): self.assertEqual(len(compare_with_baseline([Finding("R","low","t","d","a","a","e","r")], [])),1)

import unittest
from kubeguard_sentinel.rules.registry import load_rules
class TestRegistry(unittest.TestCase):
    def test_rule_count(self): self.assertEqual(len(load_rules()), 12)

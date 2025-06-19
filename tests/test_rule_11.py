import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{}); self.assertIsNotNone(Rule11().evaluate(asset))

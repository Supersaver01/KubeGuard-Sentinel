import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'run_as_non_root': False}); self.assertIsNotNone(Rule02().evaluate(asset))

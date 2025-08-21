import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'read_only_root_fs': False}); self.assertIsNotNone(Rule03().evaluate(asset))

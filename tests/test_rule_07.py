import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'resource_limits': False}); self.assertIsNotNone(Rule07().evaluate(asset))

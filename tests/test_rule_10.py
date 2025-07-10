import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'rbac_wildcard': True}); self.assertIsNotNone(Rule10().evaluate(asset))

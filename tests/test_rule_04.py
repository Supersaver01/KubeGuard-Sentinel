import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'host_network': True}); self.assertIsNotNone(Rule04().evaluate(asset))

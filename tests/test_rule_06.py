import unittest
from kubeguard_sentinel.models.asset import Asset
from kubeguard_sentinel.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'image_tag': 'latest'}); self.assertIsNotNone(Rule06().evaluate(asset))

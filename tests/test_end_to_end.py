import unittest
from kubeguard_sentinel.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'privileged': True}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)

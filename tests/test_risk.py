import unittest
from kubeguard_sentinel.engine.risk import score_severity
class TestRisk(unittest.TestCase):
    def test_severity_order(self): self.assertGreater(score_severity("critical"), score_severity("low"))

import unittest
from kubeguard_sentinel.connectors.aws_mock import AWSMockConnector
class TestConnectors(unittest.TestCase):
    def test_mock_is_local(self): self.assertEqual(AWSMockConnector([{"id":"x"}]).fetch_assets()[0]["id"], "x")

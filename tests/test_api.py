import unittest
from kubeguard_sentinel.api.routes import health
class TestAPI(unittest.TestCase):
    def test_health(self): self.assertEqual(health()["status"], "ok")

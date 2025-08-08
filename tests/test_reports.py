import unittest
from kubeguard_sentinel.engine.orchestrator import Scanner
from kubeguard_sentinel.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))

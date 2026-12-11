import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import triage
class TicketPilotTests(unittest.TestCase):
 def test_billing_category(self): self.assertEqual(triage("I was charged twice for my subscription")["category"],"billing")
 def test_urgent_priority(self): self.assertEqual(triage("Urgent: production down and all users locked out")["priority"],"high")
 def test_general_fallback(self): self.assertEqual(triage("Hello there")["category"],"general")

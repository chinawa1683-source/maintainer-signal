import unittest
from maintainer_signal.models import Item
from maintainer_signal.rules import analyze_item

class NextActionPriorityTest(unittest.TestCase):
    def test_security_action_not_overridden_by_docs(self):
        s = analyze_item(Item(number=1, title="Security: token leak in README example", body="credential exposed in docs"))
        self.assertEqual(s.priority, "critical")
        self.assertIn("private fix path", s.next_action)

    def test_security_pr_keeps_security_action(self):
        s = analyze_item(Item(number=2, title="Fix XSS vulnerability", body="", is_pull_request=True))
        self.assertIn("private fix path", s.next_action)

    def test_regression_action_not_overridden_by_docs(self):
        s = analyze_item(Item(number=3, title="Docs typo about crash recovery", body="readme spelling"))
        self.assertIn("reproduction", s.next_action)

if __name__ == "__main__":
    unittest.main()

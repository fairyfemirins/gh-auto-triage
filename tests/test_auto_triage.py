import unittest
from unittest.mock import patch
from gh_auto_triage.labeler import label_issue
from gh_auto_triage.assigner import assign_issue
from gh_auto_triage.responder import respond_to_issue


class TestAutoTriage(unittest.TestCase):
    @patch('gh_auto_triage.labeler.label_issue')
    def test_label_issue(self, mock_label):
        mock_label.return_value = ["bug"]
        labels = label_issue("owner", "repo", 1)
        self.assertEqual(labels, ["bug"])

    @patch('gh_auto_triage.assigner.assign_issue')
    def test_assign_issue(self, mock_assign):
        mock_assign.return_value = "contributor1"
        assignee = assign_issue("owner", "repo", 1, ["bug"])
        self.assertEqual(assignee, "contributor1")

    def test_respond_to_issue(self):
        response = respond_to_issue("owner", "repo", 1, ["bug"])
        self.assertEqual(response, "Thanks for reporting this bug! We'll investigate.")


if __name__ == '__main__':
    unittest.main()
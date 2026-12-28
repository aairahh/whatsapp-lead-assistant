import unittest

from lead_assistant import EVENTS, read_details, run


class LeadAssistantTest(unittest.TestCase):
    def test_levels_and_scores(self):
        result = [(row["level"], row["score"]) for row in run(EVENTS)]
        self.assertEqual(result, [("HOT", 80), ("WARM", 60), ("COLD", 20), ("OPTED_OUT", 20)])

    def test_repeats_and_delivery_notices_are_dropped(self):
        self.assertEqual(len(EVENTS), 6)
        self.assertEqual(len(run(EVENTS)), 4)

    def test_person_who_opted_out_gets_no_reply(self):
        row = run(EVENTS)[-1]
        self.assertIsNone(row["reply"])
        self.assertEqual(row["delivery"], "not_sent")

    def test_only_hot_leads_alert_the_owner(self):
        self.assertEqual([row["alert_owner"] for row in run(EVENTS)], [True, False, False, False])

    def test_crore_is_changed_to_lakh(self):
        self.assertEqual(read_details("Budget is 1.2 crore")["budget_lakh"], 120)


if __name__ == "__main__":
    unittest.main()

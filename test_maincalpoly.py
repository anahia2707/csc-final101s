# test_main_calpoly.py
#Ethan 1-50 Anahi 51-112
import unittest
import os

import Main_CALPOLY as mc
import Binge_Class


class TestMainCALPOLY(unittest.TestCase):

    def setUp(self):
        # Reset global lists before each test
        mc.time_of_recent_drink.clear()
        mc.all_students.clear()
        mc.drinker_students.clear()

        # Build a small in-memory dataset using YOUR class
        mc.time_of_recent_drink.extend([
            Binge_Class.DrinkingInfo("Recent", "2024", "Spring", "5+ drinks", "Cis Men", "1-2 times", 34.1),
            Binge_Class.DrinkingInfo("Recent", "2024", "Spring", "5+ drinks", "Cis Women", "1-2 times", 32.6),
        ])

        mc.all_students.extend([
            Binge_Class.DrinkingInfo("Student", "2024", "Spring", "Alcohol use", "Cis Men", "Any", 56.3),
            Binge_Class.DrinkingInfo("Student", "2024", "Spring", "Alcohol use", "Cis Women", "Any", 50.0),
        ])

        mc.drinker_students.extend([
            Binge_Class.DrinkingInfo("Drinkers", "2024", "Spring", "Alcohol use", "Cis Men", "Any", 70.0),
            Binge_Class.DrinkingInfo("Drinkers", "2024", "Spring", "Alcohol use", "Cis Women", "Any", 65.0),
        ])

    # -------------------------
    # Tests for your functions
    # -------------------------

    def test_highest_incident_rate_recent_returns(self):
        highest, per_thousand = mc.highest_incident_rate_recent()
        # highest should come from all_students, max(56.3, 50.0) = 56.3
        self.assertAlmostEqual(highest, 56.3)
        # per_thousand = round((highest/100)*1000) = round(563) = 563
        self.assertEqual(per_thousand, 563)

    def test_most_likely_returns_record(self):
        best = mc.most_likely()
        self.assertIsNotNone(best)
        self.assertEqual(best.group, "Cis Men")
        self.assertAlmostEqual(best.percentage, 34.1)

    def test_most_likely_empty_recent(self):
        mc.time_of_recent_drink.clear()
        best = mc.most_likely()
        self.assertIsNone(best)

    def test_average_percentage_returns(self):
        avg_women, avg_men = mc.average_percentage()

        # Men records: Recent 34.1 + Student 56.3 + Drinkers 70.0 = 160.4 / 3
        expected_men = round((34.1 + 56.3 + 70.0) / 3, 2)

        # Women records: Recent 32.6 + Student 50.0 + Drinkers 65.0 = 147.6 / 3
        expected_women = round((32.6 + 50.0 + 65.0) / 3, 2)

        self.assertAlmostEqual(avg_men, expected_men)
        self.assertAlmostEqual(avg_women, expected_women)

    def test_dictionary_summary(self):
        averages = mc.dictionary_summary()
        self.assertIn("Cis Men", averages)
        self.assertIn("Cis Women", averages)

        # Cis Men avg: (34.1 + 56.3 + 70.0) / 3
        expected_men = round((34.1 + 56.3 + 70.0) / 3, 2)
        self.assertAlmostEqual(averages["Cis Men"], expected_men)

        # Cis Women avg: (32.6 + 50.0 + 65.0) / 3
        expected_women = round((32.6 + 50.0 + 65.0) / 3, 2)
        self.assertAlmostEqual(averages["Cis Women"], expected_women)

    def test_social_responsibility_message_none(self):
        msg = mc.social_responsibility_message(None)
        self.assertIn("No recent binge drinking record found", msg)

    def test_social_responsibility_message_content(self):
        top = mc.most_likely()
        msg = mc.social_responsibility_message(top)
        self.assertIn("Cis Men", msg)
        self.assertIn("34.1", msg)

    def test_write_report_creates_file(self):
        # Prepare inputs
        highest_info = mc.highest_incident_rate_recent()
        top_recent = mc.most_likely()
        avg_info = mc.average_percentage()
        dict_info = mc.dictionary_summary()
        reflection_text = mc.social_responsibility_message(top_recent)

        out = "TEST_calpoly_report.txt"
        try:
            mc.write_report(out, highest_info, avg_info, dict_info, top_recent, reflection_text)
            self.assertTrue(os.path.exists(out))

            # Basic content checks
            with open(out, "r", encoding="utf-8") as f:
                text = f.read()
            self.assertIn("Cal Poly SLO Binge Drinking Analysis Report", text)
            self.assertIn("Dictionary Summary", text)
            self.assertIn("Social Responsibility Reflection", text)
        finally:
            if os.path.exists(out):
                os.remove(out)


if __name__ == "__main__":
    unittest.main()
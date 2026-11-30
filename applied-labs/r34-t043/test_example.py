
import unittest

from example import classify_incident, SCENARIOS


class TestCIATriad(unittest.TestCase):

    # Independent expected-result table
    EXPECTED_RESULTS = {
        "unauthorized_read": ["Confidentiality"],
        "altered_records": ["Integrity"],
        "service_outage": ["Availability"],
        "multiple_impacts": [
            "Confidentiality",
            "Integrity",
            "Availability",
        ],
    }

    def test_all_scenarios(self):
        for name, expected in self.EXPECTED_RESULTS.items():
            with self.subTest(scenario=name):
                actual = classify_incident(SCENARIOS[name])
                self.assertEqual(actual, expected)

    def test_no_impacts(self):
        incident = {
            "unauthorized_read": False,
            "unauthorized_change": False,
            "service_unavailable": False,
        }

        self.assertEqual(classify_incident(incident), [])

    def test_two_impacts(self):
        incident = {
            "unauthorized_read": True,
            "unauthorized_change": True,
            "service_unavailable": False,
        }

        self.assertEqual(
            classify_incident(incident),
            ["Confidentiality", "Integrity"]
        )

    def test_missing_field_raises_error(self):
        incident = {
            "unauthorized_read": True,
            "unauthorized_change": False,
        }

        with self.assertRaises(KeyError):
            classify_incident(incident)


if __name__ == "__main__":
    unittest.main()

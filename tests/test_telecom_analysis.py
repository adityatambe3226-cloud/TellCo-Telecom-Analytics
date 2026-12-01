
import unittest
import pandas as pd

from src.engagement_analysis import calculate_user_engagement
from src.experience_analysis import calculate_user_experience


class TestTelecomAnalysis(unittest.TestCase):

    def setUp(self):

        self.sample_data = pd.DataFrame({

            "MSISDN/Number": [
                "1001", "1001", "1002"
            ],

            "Bearer Id": [
                1, 2, 3
            ],

            "Dur. (ms)": [
                1000, 2000, 3000
            ],

            "Total DL (Bytes)": [
                10000, 20000, 30000
            ],

            "Total UL (Bytes)": [
                5000, 10000, 15000
            ],

            "TCP DL Retrans. Vol (Bytes)": [
                100, 200, 300
            ],

            "TCP UL Retrans. Vol (Bytes)": [
                50, 100, 150
            ],

            "Avg RTT DL (ms)": [
                20, 30, 40
            ],

            "Avg RTT UL (ms)": [
                10, 20, 30
            ],

            "Avg Bearer TP DL (kbps)": [
                100, 200, 300
            ],

            "Avg Bearer TP UL (kbps)": [
                50, 100, 150
            ],

            "Handset Type": [
                "Phone A", "Phone A", "Phone B"
            ]
        })

    def test_engagement_customer_count(self):

        result = calculate_user_engagement(
            self.sample_data
        )

        self.assertEqual(len(result), 2)

    def test_engagement_total_traffic(self):

        result = calculate_user_engagement(
            self.sample_data
        )

        customer_1001 = result[
            result["MSISDN/Number"] == "1001"
        ].iloc[0]

        self.assertEqual(
            customer_1001["Total_Traffic"],
            45000
        )

    def test_experience_customer_count(self):

        result = calculate_user_experience(
            self.sample_data
        )

        self.assertEqual(len(result), 2)

    def test_experience_handset(self):

        result = calculate_user_experience(
            self.sample_data
        )

        customer_1001 = result[
            result["MSISDN/Number"] == "1001"
        ].iloc[0]

        self.assertEqual(
            customer_1001["Handset_Type"],
            "Phone A"
        )


if __name__ == "__main__":
    unittest.main()

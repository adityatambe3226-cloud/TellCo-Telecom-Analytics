
import unittest
import pandas as pd

from src.satisfaction_analysis import (
    calculate_customer_satisfaction
)


class TestCustomerSatisfaction(unittest.TestCase):

    def setUp(self):

        self.engagement = pd.DataFrame({
            "MSISDN/Number": [1001, 1002, 1003, 1004, 1005, 1006],
            "Session_Frequency": [2, 5, 8, 3, 7, 10],
            "Total_Duration": [1000, 2000, 3000, 1500, 2500, 4000],
            "Total_Traffic": [10000, 20000, 30000, 15000, 25000, 40000]
        })

        self.experience = pd.DataFrame({
            "MSISDN/Number": [1001, 1002, 1003, 1004, 1005, 1006],
            "Avg_TCP_Retransmission": [100, 200, 300, 150, 250, 400],
            "Avg_RTT": [20, 30, 40, 25, 35, 45],
            "Avg_Throughput": [100, 200, 300, 150, 250, 400]
        })

    def test_customer_count(self):

        result = calculate_customer_satisfaction(
            self.engagement,
            self.experience
        )

        self.assertEqual(len(result), 6)

    def test_satisfaction_score_range(self):

        result = calculate_customer_satisfaction(
            self.engagement,
            self.experience
        )

        self.assertTrue(
            result["Satisfaction_Score"].between(0, 1).all()
        )

    def test_required_columns(self):

        result = calculate_customer_satisfaction(
            self.engagement,
            self.experience
        )

        required = [
            "Engagement_Score",
            "Experience_Score",
            "Satisfaction_Score",
            "Satisfaction_Level"
        ]

        for column in required:
            self.assertIn(column, result.columns)


if __name__ == "__main__":
    unittest.main()

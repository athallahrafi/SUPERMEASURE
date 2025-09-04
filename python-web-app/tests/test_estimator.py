import unittest
from app.estimator import estimate_performance

class TestEstimator(unittest.TestCase):

    def test_estimate_performance_valid_data(self):
        # Test with valid experimental data
        data = [1, 2, 3, 4, 5]
        expected_result = 3.0  # Example expected result
        result = estimate_performance(data)
        self.assertEqual(result, expected_result)

    def test_estimate_performance_empty_data(self):
        # Test with empty data
        data = []
        expected_result = None  # Example expected result for empty data
        result = estimate_performance(data)
        self.assertEqual(result, expected_result)

    def test_estimate_performance_invalid_data(self):
        # Test with invalid data
        data = ["a", "b", "c"]
        with self.assertRaises(TypeError):
            estimate_performance(data)

if __name__ == '__main__':
    unittest.main()
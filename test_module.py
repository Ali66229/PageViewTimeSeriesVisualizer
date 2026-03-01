# test_module.py
import unittest
import numpy as np
from demographic_data_analyzer import calculate_demographic_data

class TestDemographicDataAnalyzer(unittest.TestCase):
    def setUp(self):
        # Run the calculation and store results
        self.results = calculate_demographic_data(print_data=False)

    def test_race_count(self):
        race_count = self.results['race_count']
        self.assertIsInstance(race_count, dict)
        self.assertIn('White', race_count)
        self.assertGreater(race_count['White'], 0)

    def test_average_age_men(self):
        avg_age_men = self.results['average_age_men']
        self.assertIsInstance(avg_age_men, float)
        self.assertGreater(avg_age_men, 0)

    def test_percentage_bachelors(self):
        perc_bachelors = self.results['percentage_bachelors']
        self.assertIsInstance(perc_bachelors, float)
        self.assertGreaterEqual(perc_bachelors, 0)
        self.assertLessEqual(perc_bachelors, 100)

    def test_higher_education_rich(self):
        higher_edu_rich = self.results['higher_education_rich']
        self.assertIsInstance(higher_edu_rich, float)
        self.assertGreaterEqual(higher_edu_rich, 0)
        self.assertLessEqual(higher_edu_rich, 100)

    def test_lower_education_rich(self):
        lower_edu_rich = self.results['lower_education_rich']
        self.assertIsInstance(lower_edu_rich, float)
        self.assertGreaterEqual(lower_edu_rich, 0)
        self.assertLessEqual(lower_edu_rich, 100)

    def test_min_work_hours(self):
        min_hours = self.results['min_work_hours']
        # Accept both Python int and numpy integer types
        self.assertIsInstance(min_hours, (int, np.integer))

    def test_rich_percentage_min_hours(self):
        perc_rich_min_hours = self.results['rich_percentage_min_hours']
        self.assertIsInstance(perc_rich_min_hours, float)
        self.assertGreaterEqual(perc_rich_min_hours, 0)
        self.assertLessEqual(perc_rich_min_hours, 100)

    def test_highest_earning_country(self):
        country = self.results['highest_earning_country']
        self.assertIsInstance(country, str)
        self.assertGreater(len(country), 0)

    def test_highest_earning_country_percentage(self):
        country_perc = self.results['highest_earning_country_percentage']
        self.assertIsInstance(country_perc, float)
        self.assertGreaterEqual(country_perc, 0)
        self.assertLessEqual(country_perc, 100)

    def test_top_occupation_in_india(self):
        top_occ = self.results['top_IN_occupation']
        self.assertIsInstance(top_occ, str)
        self.assertGreater(len(top_occ), 0)

if __name__ == '__main__':
    unittest.main()
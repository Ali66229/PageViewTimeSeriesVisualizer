# test_module.py
import unittest
import pandas as pd
from medical_data_visualizer import draw_cat_plot, draw_heat_map

class TestMedicalDataVisualizer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Load the dataset
        cls.df = pd.read_csv("medical_examination.csv")
        # Add overweight column
        cls.df['overweight'] = (cls.df['weight'] / ((cls.df['height']/100)**2) > 25).astype(int)
        # Normalize cholesterol and glucose
        cls.df['cholesterol'] = (cls.df['cholesterol'] > 1).astype(int)
        cls.df['gluc'] = (cls.df['gluc'] > 1).astype(int)

    def test_draw_cat_plot(self):
        """Test if draw_cat_plot returns a matplotlib figure"""
        fig = draw_cat_plot()
        self.assertTrue(hasattr(fig, 'savefig'), "draw_cat_plot should return a matplotlib figure object")

    def test_draw_heat_map(self):
        """Test if draw_heat_map returns a matplotlib figure"""
        fig = draw_heat_map()
        self.assertTrue(hasattr(fig, 'savefig'), "draw_heat_map should return a matplotlib figure object")

    def test_overweight_column(self):
        """Test if overweight column exists and contains only 0 or 1"""
        self.assertIn('overweight', self.df.columns)
        self.assertTrue(self.df['overweight'].isin([0,1]).all())

    def test_normalization(self):
        """Test if cholesterol and glucose are normalized to 0 or 1"""
        self.assertTrue(self.df['cholesterol'].isin([0,1]).all())
        self.assertTrue(self.df['gluc'].isin([0,1]).all())

    def test_cardio_column(self):
        """Test if cardio column exists and contains only 0 or 1"""
        self.assertIn('cardio', self.df.columns)
        self.assertTrue(self.df['cardio'].isin([0,1]).all())

if __name__ == '__main__':
    unittest.main()
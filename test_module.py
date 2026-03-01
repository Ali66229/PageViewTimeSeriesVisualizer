import unittest
import pandas as pd
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

class TestTimeSeriesVisualizer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Fake dataset for testing
        dates = pd.date_range(start="2016-05-09", end="2019-12-03")
        values = pd.Series(range(len(dates)))  # sequential dummy page views
        cls.df = pd.DataFrame({'date': dates, 'value': values})
        cls.df['date'] = pd.to_datetime(cls.df['date'])
        cls.df.set_index('date', inplace=True)

    def test_draw_line_plot(self):
        fig = draw_line_plot(self.df.copy())
        self.assertIsNotNone(fig, "Line plot figure should not be None")

    def test_draw_bar_plot(self):
        fig = draw_bar_plot(self.df.copy())
        self.assertIsNotNone(fig, "Bar plot figure should not be None")

    def test_draw_box_plot(self):
        fig = draw_box_plot(self.df.copy())
        self.assertIsNotNone(fig, "Box plot figure should not be None")

if __name__ == '__main__':
    unittest.main()
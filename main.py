from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

if __name__ == "__main__":
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
    print("All plots generated and saved!")

import unittest
import test_module

if __name__ == "__main__":
    # Run all tests from test_module.py
    unittest.main()
# main.py

from medical_data_visualizer import draw_cat_plot, draw_heat_map
import matplotlib.pyplot as plt
import unittest
import test_module  # your provided test_module.py for testing

if __name__ == "__main__":
    # Draw categorical plot
    cat_fig = draw_cat_plot()
    cat_fig.savefig("catplot.png")  # save to file
    plt.close(cat_fig)

    # Draw heat map
    heat_fig = draw_heat_map()
    heat_fig.savefig("heatmap.png")  # save to file
    plt.close(heat_fig)

    print("Plots generated and saved as 'catplot.png' and 'heatmap.png'.\n")

    # Run unit tests
    print("Running unit tests...\n")
    unittest.TextTestRunner().run(unittest.TestLoader().loadTestsFromModule(test_module))
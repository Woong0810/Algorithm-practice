from data_city import City, five_letter_cities
# from pyvisalgo import KruskalVisualizer as Visualizer
from pyvisalgo import PlanarVisualizer as Visualizer
import data_sample_cities as dsc

if __name__ == '__main__':
    vis = Visualizer('Cities')
    beg = 146
    end = 172
    cities = five_letter_cities[beg:end]
    cities, edges = dsc.cities, dsc.edges
    vis.setup(vis.get_main_module())
    vis.draw()
    vis.end()
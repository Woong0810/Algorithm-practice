from data_city import City, five_letter_cities
# from pyvisalgo import KruskalVisualizer as Visualizer
from pyvisalgo import KruskalVisualizer as Visualizer
import data_sample_cities as dsc

if __name__ == '__main__':
    vis = Visualizer('MST - Kruskal')
    while True:
        cities, edges = dsc.cities, dsc.edges
        vis.setup(vis.get_main_module())
        vis.draw()
        again = vis.end()
        if not again: break
        dsc.random()
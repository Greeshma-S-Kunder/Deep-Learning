from data import linear_data
from visual import plot_2d_data

def main():
    x, y = linear_data()
    plot_2d_data(x, y, title="lineraly separarble data")

if __name__ :
    main()

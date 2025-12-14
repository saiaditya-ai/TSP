# Traveling Salesman Problem (TSP) Simulator

A comprehensive TSP solver with multiple algorithms and an interactive Streamlit UI for visualization.

## Features

- **Multiple Algorithms**: 
  - Nearest Neighbour (Greedy approach)
  - Branch and Bound (Optimal for small instances)
  - A* Search (Heuristic-based optimal search)
  - Genetic Algorithm (Evolutionary approach)

- **Interactive UI**: Built with Streamlit for easy visualization and experimentation
- **Multiple Problem Sizes**: Test with 5, 10, or 12 cities
- **Visual Tour Display**: See the optimal path on a 2D plot

## Project Structure

```
.
├── algorithms/
│   ├── a_star.py              # A* search implementation
│   ├── branch_and_bound.py    # Branch and Bound algorithm
│   ├── genetic_algorithm.py   # Genetic Algorithm implementation
│   └── nearest_neighbour.py   # Nearest Neighbour heuristic
├── data/
│   ├── cities_small.json      # 5 cities dataset
│   ├── cities_10.json         # 10 cities dataset
│   └── cities_12.json         # 12 cities dataset
├── ui/
│   └── streamlit_app.py       # Streamlit web interface
└── utils/
    └── distance.py            # Distance calculation utilities
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/saiaditya-ai/TSP.git
cd TSP
```

2. Install required dependencies:
```bash
pip install numpy matplotlib streamlit
```

## Usage

Run the Streamlit app:
```bash
streamlit run ui/streamlit_app.py
```

The app will open in your browser where you can:
1. Select a problem size (5, 10, or 12 cities)
2. Choose an algorithm
3. Click "Run" to see the solution

## Algorithms

### Nearest Neighbour
A greedy algorithm that starts from a city and always moves to the nearest unvisited city. Fast but not optimal.

### Branch and Bound
An exact algorithm that explores all possible solutions systematically while pruning branches that cannot lead to better solutions. Optimal for small problem sizes.

### A* Search
Uses a heuristic (MST-based lower bound) to guide the search towards optimal solutions efficiently. Guarantees optimal solutions.

### Genetic Algorithm
An evolutionary algorithm that evolves a population of solutions over generations using crossover and mutation. Good for larger problem instances where exact methods are too slow.

## Algorithm Selection Guide

- **5 cities**: Use Branch & Bound, A*, or Nearest Neighbour
- **10-12 cities**: Use Genetic Algorithm or Nearest Neighbour (exact methods become slow)

## License

MIT License

## Author

saiaditya-ai

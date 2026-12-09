# Travelling Salesman Problem: AI Search and Optimisation

## Project Overview

This project is part of my MSc Artificial Intelligence studies
at the University of the West of England (UWE Bristol), for
the AI for Search and Optimisation module.

The aim of this project is to investigate, implement and
evaluate two optimisation algorithms for solving the
Travelling Salesman Problem (TSP).

The problem involves finding a minimum-distance route that
visits every city exactly once before returning to the
starting city.

## Selected Algorithms

I have selected two optimisation approaches:

- Simulated Annealing (SA)
- Genetic Algorithm (GA)

I intend to implement both algorithms from scratch in Python
and compare their performance under controlled experimental
conditions.

## Research Objectives

- Investigate the effectiveness of both optimisation algorithms.
- Explore the impact of algorithm parameters on solution quality.
- Compare computational efficiency and execution time.
- Analyse convergence behaviour and solution robustness.
- Evaluate scalability across different problem sizes.
- Ensure experimental reproducibility through controlled
  random seeds and consistent evaluation criteria.

## Dataset

The project uses a university-provided dataset containing
50 cities, each represented by a unique identifier and
two-dimensional Cartesian coordinates.

The dataset contains three columns:

- City: Unique city identifier.
- X: Horizontal coordinate.
- Y: Vertical coordinate.

The original dataset is preserved without modification.

The dataset is currently excluded from version control because
its redistribution permissions have not been established.
Authorised users should place the original dataset in
`data/cities.csv`.

## Development Environment

- Language: Python 3.14.2
- IDE: Visual Studio Code
- Experimental environment: Jupyter Notebook
- Version control: Git and GitHub
- Operating system: Windows

## Project Structure

```text
tsp-search-optimisation/
├── data/                  # Original dataset
├── docs/                  # Research and AI documentation
├── notebooks/             # Experiments and analysis
├── results/               # Experimental outputs and figures
├── src/                   # Algorithm implementations
├── tests/                 # Automated tests
├── .gitignore
├── README.md
├── requirements.txt
└── requirements-lock.txt
```

## Installation

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```cmd
.venv\Scripts\activate.bat
```

Install the recorded project dependencies:

```bash
python -m pip install -r requirements-lock.txt
```

## Experimental Reproducibility

I intend to use independent experimental runs, recorded random
seeds, consistent computational budgets and documented algorithm
parameters to support reproducibility and fair comparison.

## Project Status

Currently in the initial development and research stage.

## Author

Zakaria Dahlab

MSc Artificial Intelligence

University of the West of England (UWE Bristol)

Academic Year 2026/2027
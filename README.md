# Travelling Salesman Problem — Search and Optimisation

A comparative investigation of Simulated Annealing (SA) and Genetic Algorithms (GA) for solving the Travelling Salesman Problem using Python.

**Author:** Zakaria Dahlab  
**Student ID:** 23082597  
**Module:** AI for Search and Optimisation  
**University:** UWE Bristol  
**Programme:** MSc Artificial Intelligence  

---

## 1. Project Overview

The objective of this project is to find the shortest possible route through a dataset of 50 cities, visiting each city exactly once before returning to the starting location.

I implemented two stochastic optimisation algorithms and investigated their performance in terms of solution quality, convergence, robustness, execution time and scalability.

Rather than relying on individual executions, I conducted repeated experiments under equivalent objective evaluation budgets to provide a controlled and reproducible comparison.

## 2. Algorithm Implementations

### Simulated Annealing (SA)

My implementation uses:

- Random permutation initialisation.
- 2-opt neighbourhood generation.
- Probabilistic acceptance of worse solutions.
- Geometric cooling.
- Best-so-far solution tracking.

The acceptance of worse solutions allows the algorithm to escape local optima during the earlier stages of the search. As the temperature decreases, the algorithm becomes increasingly selective.

### Genetic Algorithm (GA)

My implementation uses:

- Permutation-based population representation.
- Tournament selection.
- Order Crossover (OX).
- Inversion mutation.
- Elitism.

The population-based approach allows multiple candidate solutions to evolve through selection, crossover and mutation.

Both algorithms use a shared Euclidean distance matrix and route evaluation function to ensure consistency.

## 3. Repository Structure

```text
tsp-search-optimisation/
├── data/
│   └── cities.csv
├── docs/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_simulated_annealing.ipynb
│   ├── 03_genetic_algorithm.ipynb
│   ├── 04_parameter_tuning.ipynb
│   ├── 05_final_experiments.ipynb
│   └── 06_statistical_analysis.ipynb
├── results/
│   ├── tuning/
│   ├── final/
│   └── figures/
├── src/
│   ├── __init__.py
│   ├── problem.py
│   ├── simulated_annealing.py
│   ├── genetic_algorithm.py
│   └── experiments.py
├── tests/
│   ├── test_problem.py
│   └── test_algorithms.py
├── .gitignore
├── requirements.txt
├── requirements-lock.txt
└── README.md
```

## 4. Installation and Setup

The project was developed using Python 3.14.2 and Visual Studio Code.

### Clone the Repository

```bash
git clone https://github.com/zakariadahlabdev/tsp-search-optimisation.git
cd tsp-search-optimisation
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```cmd
.venv\Scripts\activate.bat
```

Alternatively, if Windows uses the Python launcher:

```cmd
py -3.14 -m venv .venv
.venv\Scripts\activate.bat
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

For the exact dependency versions used during development:

```bash
python -m pip install -r requirements-lock.txt
```

Ensure that the supplied dataset is available at:

```text
data/cities.csv
```

## 5. Running the Project

Open the project in Visual Studio Code with the Python and Jupyter extensions installed.

Select the virtual environment (.venv) as the Jupyter Notebook kernel and execute the notebooks in numerical order.

| Notebook | Purpose |
|---|---|
| 01 | Dataset exploration and validation |
| 02 | Simulated Annealing implementation and baseline evaluation |
| 03 | Genetic Algorithm implementation and baseline evaluation |
| 04 | Parameter tuning |
| 05 | Final comparative experiments |
| 06 | Statistical analysis and visualisation |

The experimental results are automatically exported to the `results/` directory.

If the saved experimental results are already available, the statistical analysis notebook can be executed without repeating the optimisation experiments.

## 6. Experimental Methodology

I used an identical objective evaluation budget for both algorithms to ensure a fair comparison.

Separate random seeds were used during parameter tuning and final evaluation to reduce the risk of selecting configurations based on the final experimental results.

| Experimental Setting | Value |
|---|---:|
| Problem sizes | 10, 20, 30, 40 and 50 |
| Final runs per algorithm per size | 30 |
| Objective evaluations per run | 20,000 |
| Parameter configurations tested | 27 |
| Parameter tuning runs | 135 |
| Final experimental runs | 300 |
| Total tuning and final runs | 435 |
| Total objective evaluations | 8,700,000 |
| Tuning seeds | 100–104 |
| Final experimental seeds | 1000–1029 |

### Selected Parameters

The final configurations were selected according to mean solution quality during parameter tuning.

| Algorithm | Parameter | Selected Value |
|---|---|---:|
| SA | Initial temperature | 100 |
| SA | Cooling rate | 0.9995 |
| GA | Population size | 50 |
| GA | Tournament size | 3 |
| GA | Mutation probability | 0.4 |
| GA | Crossover probability | 0.8 |

## 7. Experimental Results

### 7.1 Solution Quality

| Number of Cities | SA Mean Distance | GA Mean Distance |
|---:|---:|---:|
| 10 | 314.97 | 314.97 |
| 20 | 399.04 | 402.44 |
| 30 | 457.28 | 466.28 |
| 40 | 516.05 | 527.30 |
| 50 | 589.30 | 622.61 |

SA achieved equal or lower mean route distances across all tested problem sizes.

### 7.2 Detailed 50-City Results

| Metric | SA | GA |
|---|---:|---:|
| Best distance | 563.02 | 587.69 |
| Mean distance | 589.30 | 622.61 |
| Median distance | 589.17 | 622.39 |
| Worst distance | 615.83 | 676.25 |
| Standard deviation | 13.91 | 18.33 |
| Mean runtime (seconds) | 0.482 | 1.164 |

SA achieved approximately:

- 5.35% shorter mean route distances.
- 4.20% shorter best route distance.
- 58.5% lower mean execution time.

(<p align="center">
  <img src="results/figures/02_solution_quality_50.png" width="500" alt="50-city solution quality">
</p>)

*Figure 1: Distribution of final route distances across 30 independent runs per algorithm.*

### 7.3 Convergence Behaviour

<p align="center">
  <img src="results/figures/03_convergence_comparison.png" width="600" alt="Convergence comparison">
</p>

*Figure 2: Mean best-so-far route distance across 20,000 objective evaluations.*

GA demonstrated faster initial improvement, while SA overtook it after approximately 4,700 objective evaluations.

SA subsequently achieved shorter routes and largely stabilised after approximately 10,000–12,000 evaluations.

### 7.4 Computational Scalability

<p align="center">
  <img src="results/figures/05_runtime_scalability.png" width="550" alt="Runtime scalability">
</p>

*Figure 3: Mean execution time across different problem sizes.*

SA consistently required less computational time than GA under the fixed objective evaluation budget.

The relatively stable runtimes should not be interpreted as constant computational complexity, since the evaluation budget was fixed and the tested problem sizes were limited.

### 7.5 Convergence Across Problem Sizes

<p align="center">
  <img src="results/figures/08_convergence_scalability.png" width="750" alt="Convergence scalability">
</p>

*Figure 4: Comparative convergence behaviour across all five problem sizes.*

### 7.6 Best Discovered Routes

<p align="center">
  <img src="results/figures/07_best_routes.png" width="650" alt="Best discovered routes">
</p>

*Figure 5: Shortest routes discovered by SA and GA for the 50-city instance.*

The shortest discovered routes are exported as external CSV files:

- `results/final/sa_best_route_50.csv`
- `results/final/ga_best_route_50.csv`

The exported sequences represent closed tours that return to the starting city.

## 8. Statistical Analysis

I used the two-sided Mann–Whitney U test to investigate differences in solution quality between the algorithms.

Holm correction was applied to account for multiple comparisons, and Cliff's delta was calculated to measure the magnitude of the observed differences.

| Cities | Adjusted p-value | Cliff's Delta | Effect Size |
|---:|---:|---:|---|
| 10 | 1.0000 | 0.000 | Negligible |
| 20 | 0.0327 | 0.200 | Small |
| 30 | 0.0225 | 0.409 | Medium |
| 40 | 0.0327 | 0.372 | Medium |
| 50 | 3.26e-08 | 0.873 | Large |

Statistically significant differences were identified for the 20, 30, 40 and 50-city instances at a significance level of 0.05.

The 50-city comparison demonstrated a large effect size in favour of SA.

These results support the observed performance advantage of SA under the selected experimental conditions.

## 9. Testing and Code Quality

The project contains 13 automated tests covering:

- Euclidean distance calculations.
- Closed route distance calculations.
- Route validity.
- Random route generation.
- 2-opt neighbourhood generation.
- Order Crossover.
- Algorithm correctness.
- Reproducibility.
- Invalid parameter handling.
- Objective evaluation budget compliance.

Run the automated tests using:

```bash
python -m pytest tests/ -v
```

Code formatting and linting are performed using Ruff.

```bash
ruff format src tests
ruff check src tests
```

The implementation separates problem-specific functions, optimisation algorithms and experimental procedures to improve readability, maintainability and reusability.

## 10. Generated Results

The project exports experimental results for further analysis and reproducibility.

| File | Description |
|---|---|
| `sa_tuning_raw.csv` | Individual SA tuning results |
| `ga_tuning_raw.csv` | Individual GA tuning results |
| `sa_tuning_summary.csv` | Aggregated SA tuning results |
| `ga_tuning_summary.csv` | Aggregated GA tuning results |
| `raw_results.csv` | All 300 final experimental runs |
| `summary_results.csv` | Aggregated performance statistics |
| `statistical_tests.csv` | Hypothesis testing and effect sizes |
| `relative_performance.csv` | Relative performance comparison |
| `convergence_histories.npz` | Recorded convergence histories |
| `best_routes.json` | Best discovered solutions |
| `problem_instances.json` | Experimental problem instances |
| `experiment_metadata.json` | Experimental settings and metadata |

All generated figures are stored in `results/figures/`.

## 11. Limitations

Although both algorithms successfully discovered valid and substantially improved routes, neither guarantees global optimality.

The main limitations of this investigation are:

- One problem instance was investigated per problem size.
- The maximum problem size was limited to 50 cities.
- Both algorithms used a fixed objective evaluation budget.
- Parameter tuning was restricted to selected configurations.
- The true global optimum was not independently established.

Consequently, the findings should not be interpreted as evidence that SA universally outperforms GA.

Distances are expressed in coordinate units rather than geographical distances.

## 12. Conclusion

Both algorithms successfully addressed the Travelling Salesman Problem and substantially reduced route distances during optimisation.

Under the selected experimental conditions, SA demonstrated better overall solution quality, computational efficiency and robustness.

GA showed stronger initial convergence, but SA achieved better final performance, particularly as the problem size increased.

This investigation demonstrates the importance of parameter selection, controlled experimentation and statistical evaluation when comparing stochastic optimisation algorithms.

## 13. AI Acknowledgement

Generative AI was used to support algorithm implementation, learning, Jupyter Notebook organisation, visualisation, testing, debugging and documentation.

Experimental measurements were obtained by executing the implemented algorithms.

## 14. Academic Context

This project was developed for the AI for Search and Optimisation module at UWE Bristol as part of the MSc Artificial Intelligence programme.

The supplied dataset is used for academic purposes. Its redistribution licence has not been independently established.

---

**Author:** Zakaria Dahlab  
**Academic Year:** 2026/2027
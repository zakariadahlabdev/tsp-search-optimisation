"""Simulated Annealing algorithm for the Travelling Salesman Problem."""

import math

import numpy as np

from src.problem import (
    calculate_route_distance,
    generate_random_route,
)


def two_opt(route, rng):
    """Generate a neighbouring route using segment reversal."""
    i, j = sorted(rng.choice(len(route), size=2, replace=False))

    neighbour = route.copy()
    neighbour[i : j + 1] = neighbour[i : j + 1][::-1]

    return neighbour


def simulated_annealing(
    distance_matrix,
    initial_temperature=100.0,
    cooling_rate=0.9995,
    max_evaluations=20000,
    seed=None,
):
    """Optimise a TSP route using Simulated Annealing."""
    if initial_temperature <= 0:
        raise ValueError("Temperature must be positive.")

    if not 0 < cooling_rate < 1:
        raise ValueError("Cooling rate must be between 0 and 1.")

    if max_evaluations < 1:
        raise ValueError("At least one evaluation is required.")

    rng = np.random.default_rng(seed)
    num_cities = len(distance_matrix)

    # Generate and evaluate the initial solution
    current_route = generate_random_route(num_cities, rng)
    current_distance = calculate_route_distance(current_route, distance_matrix)

    best_route = current_route.copy()
    best_distance = current_distance

    temperature = initial_temperature
    history = [best_distance]

    # The initial solution counts as one evaluation
    for _ in range(max_evaluations - 1):
        neighbour = two_opt(current_route, rng)
        neighbour_distance = calculate_route_distance(neighbour, distance_matrix)

        delta = neighbour_distance - current_distance

        # Accept improvements or probabilistically accept worse routes
        if delta <= 0 or rng.random() < math.exp(-delta / temperature):
            current_route = neighbour
            current_distance = neighbour_distance

        # Preserve the best solution discovered
        if current_distance < best_distance:
            best_route = current_route.copy()
            best_distance = current_distance

        history.append(best_distance)

        # Geometric cooling with numerical protection
        temperature = max(temperature * cooling_rate, 1e-12)

    return best_route, best_distance, history

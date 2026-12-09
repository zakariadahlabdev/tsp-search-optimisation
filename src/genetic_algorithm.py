"""Genetic Algorithm for the Travelling Salesman Problem."""

import numpy as np

from src.problem import (
    calculate_route_distance,
    generate_random_route,
)
from src.simulated_annealing import two_opt


def tournament_selection(population, distances, tournament_size, rng):
    """Select a parent through tournament selection."""
    candidates = rng.choice(
        len(population),
        size=tournament_size,
        replace=False,
    )

    winner = candidates[np.argmin(distances[candidates])]

    return population[winner]


def order_crossover(parent1, parent2, rng):
    """Create a valid offspring using Order Crossover."""
    n = len(parent1)
    start, end = sorted(rng.choice(n, size=2, replace=False))

    child = np.full(n, -1, dtype=int)

    # Inherit a segment from the first parent
    child[start : end + 1] = parent1[start : end + 1]

    inherited = set(child[start : end + 1])

    # Read the second parent in cyclic order
    ordered_parent = np.concatenate((parent2[end + 1 :], parent2[: end + 1]))

    remaining = [city for city in ordered_parent if city not in inherited]

    # Fill empty positions in cyclic order
    positions = list(range(end + 1, n)) + list(range(start))

    child[positions] = remaining

    return child


def genetic_algorithm(
    distance_matrix,
    population_size=100,
    tournament_size=3,
    crossover_rate=0.9,
    mutation_rate=0.2,
    max_evaluations=20000,
    seed=None,
):
    """Optimise a TSP route using a Genetic Algorithm."""
    if population_size < 2:
        raise ValueError("Population must contain at least two routes.")

    if not 2 <= tournament_size <= population_size:
        raise ValueError("Invalid tournament size.")

    if not 0 <= crossover_rate <= 1:
        raise ValueError("Invalid crossover rate.")

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Invalid mutation rate.")

    if max_evaluations < population_size:
        raise ValueError("Evaluation budget is too small.")

    rng = np.random.default_rng(seed)
    num_cities = len(distance_matrix)

    population = [
        generate_random_route(num_cities, rng) for _ in range(population_size)
    ]

    distances = np.empty(population_size)
    best_distance = float("inf")
    best_route = None
    history = []

    # Evaluate the initial population
    for i, route in enumerate(population):
        distance = calculate_route_distance(route, distance_matrix)

        distances[i] = distance

        if distance < best_distance:
            best_distance = distance
            best_route = route.copy()

        history.append(best_distance)

    evaluations = population_size

    while evaluations < max_evaluations:
        # Elitism: preserve the best route without reevaluation
        new_population = [best_route.copy()]
        new_distances = [best_distance]

        while len(new_population) < population_size and evaluations < max_evaluations:
            parent1 = tournament_selection(population, distances, tournament_size, rng)

            parent2 = tournament_selection(population, distances, tournament_size, rng)

            # Crossover
            if rng.random() < crossover_rate:
                child = order_crossover(parent1, parent2, rng)
            else:
                child = parent1.copy()

            # Inversion mutation
            if rng.random() < mutation_rate:
                child = two_opt(child, rng)

            child_distance = calculate_route_distance(child, distance_matrix)

            evaluations += 1

            new_population.append(child)
            new_distances.append(child_distance)

            if child_distance < best_distance:
                best_distance = child_distance
                best_route = child.copy()

            history.append(best_distance)

        population = new_population
        distances = np.array(new_distances)

    return best_route, best_distance, history

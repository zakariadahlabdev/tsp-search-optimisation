"""Correctness and reproducibility tests for SA and GA."""

import numpy as np
import pandas as pd
import pytest

from src.problem import (
    create_distance_matrix,
    calculate_route_distance,
    is_valid_route,
)
from src.simulated_annealing import simulated_annealing, two_opt
from src.genetic_algorithm import genetic_algorithm, order_crossover


@pytest.fixture
def distance_matrix():
    """Create a small TSP instance with a known optimal distance."""
    cities = pd.DataFrame(
        {
            "City": ["A", "B", "C", "D"],
            "X": [0, 10, 10, 0],
            "Y": [0, 0, 10, 10],
        }
    )

    return create_distance_matrix(cities)


def test_two_opt():
    rng = np.random.default_rng(42)
    route = np.arange(50)

    for _ in range(100):
        neighbour = two_opt(route, rng)
        assert is_valid_route(neighbour, 50)

    # Verify that the original route was not modified
    np.testing.assert_array_equal(route, np.arange(50))


def test_order_crossover():
    rng = np.random.default_rng(42)

    for _ in range(100):
        parent1 = rng.permutation(50)
        parent2 = rng.permutation(50)

        child = order_crossover(parent1, parent2, rng)

        assert is_valid_route(child, 50)


@pytest.mark.parametrize(
    "algorithm",
    [simulated_annealing, genetic_algorithm],
)
def test_algorithm_correctness(algorithm, distance_matrix):
    route, distance, history = algorithm(
        distance_matrix,
        max_evaluations=1000,
        seed=42,
    )

    assert is_valid_route(route, 4)
    assert distance == pytest.approx(calculate_route_distance(route, distance_matrix))
    assert distance == pytest.approx(40.0)
    assert len(history) == 1000
    assert np.all(np.diff(history) <= 0)
    assert history[-1] == pytest.approx(distance)


@pytest.mark.parametrize(
    "algorithm",
    [simulated_annealing, genetic_algorithm],
)
def test_reproducibility(algorithm, distance_matrix):
    first = algorithm(
        distance_matrix,
        max_evaluations=1000,
        seed=42,
    )

    second = algorithm(
        distance_matrix,
        max_evaluations=1000,
        seed=42,
    )

    np.testing.assert_array_equal(first[0], second[0])
    assert first[1] == second[1]
    np.testing.assert_array_equal(first[2], second[2])


def test_invalid_sa_temperature(distance_matrix):
    with pytest.raises(ValueError):
        simulated_annealing(
            distance_matrix,
            initial_temperature=-10,
        )


def test_invalid_ga_mutation_rate(distance_matrix):
    with pytest.raises(ValueError):
        genetic_algorithm(
            distance_matrix,
            mutation_rate=1.5,
        )


def test_ga_partial_generation(distance_matrix):
    route, distance, history = genetic_algorithm(
        distance_matrix,
        population_size=20,
        max_evaluations=107,
        seed=42,
    )

    assert len(history) == 107
    assert is_valid_route(route, 4)
    assert history[-1] == pytest.approx(distance)

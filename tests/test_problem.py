"""Tests for the shared TSP functions."""

import numpy as np
import pandas as pd
import pytest

from src.problem import (
    calculate_route_distance,
    create_distance_matrix,
    generate_random_route,
    is_valid_route,
)


def test_distance_matrix():
    cities = pd.DataFrame({
        "City": ["A", "B", "C"],
        "X": [0, 3, 3],
        "Y": [0, 0, 4]
    })

    matrix = create_distance_matrix(cities)

    expected = np.array([
        [0, 3, 5],
        [3, 0, 4],
        [5, 4, 0]
    ])

    np.testing.assert_allclose(matrix, expected)


def test_route_distance():
    matrix = np.array([
        [0, 3, 5],
        [3, 0, 4],
        [5, 4, 0]
    ])

    route = np.array([0, 1, 2])

    assert calculate_route_distance(route, matrix) == pytest.approx(12)


def test_random_route():
    rng = np.random.default_rng(42)
    route = generate_random_route(50, rng)

    assert is_valid_route(route, 50)


def test_invalid_route():
    route = np.array([0, 1, 1, 3])

    assert not is_valid_route(route, 4)
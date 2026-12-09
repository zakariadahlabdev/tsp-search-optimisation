"""Shared functions for representing and evaluating TSP solutions."""

from pathlib import Path

import numpy as np
import pandas as pd


def load_cities(file_path: str | Path) -> pd.DataFrame:
    """Load and validate city coordinates from a CSV file."""
    cities = pd.read_csv(file_path)

    if list(cities.columns) != ["City", "X", "Y"]:
        raise ValueError("Expected columns: City, X, Y.")

    if len(cities) < 2:
        raise ValueError("At least two cities are required.")

    if cities.isna().any().any():
        raise ValueError("Dataset contains missing values.")

    if cities["City"].duplicated().any():
        raise ValueError("City identifiers must be unique.")

    coordinates = cities[["X", "Y"]].to_numpy(dtype=float)

    if not np.isfinite(coordinates).all():
        raise ValueError("Coordinates must be finite numbers.")

    return cities


def create_distance_matrix(cities: pd.DataFrame) -> np.ndarray:
    """Calculate pairwise Euclidean distances between cities."""
    coordinates = cities[["X", "Y"]].to_numpy(dtype=float)

    differences = (
        coordinates[:, np.newaxis, :]
        - coordinates[np.newaxis, :, :]
    )

    return np.linalg.norm(differences, axis=2)


def generate_random_route(
    num_cities: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Generate a random permutation of city indices."""
    return rng.permutation(num_cities)


def is_valid_route(route: np.ndarray, num_cities: int) -> bool:
    """Check whether a route visits every city exactly once."""
    route = np.asarray(route)

    return (
        route.ndim == 1
        and np.issubdtype(route.dtype, np.integer)
        and len(route) == num_cities
        and np.array_equal(
            np.sort(route), np.arange(num_cities)
        )
    )


def calculate_route_distance(
    route: np.ndarray,
    distance_matrix: np.ndarray
) -> float:
    """Calculate the total distance of a closed TSP route."""
    next_cities = np.roll(route, -1)

    return float(
        distance_matrix[route, next_cities].sum()
    )
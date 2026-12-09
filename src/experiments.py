"""Shared experimental framework for TSP optimisation algorithms."""

from time import perf_counter

import numpy as np

from src.problem import calculate_route_distance, is_valid_route


def run_experiment(
    algorithm,
    distance_matrix,
    parameters,
    seed,
    max_evaluations=20000,
):
    """Execute one optimisation run and record its performance."""
    start = perf_counter()

    route, distance, history = algorithm(
        distance_matrix,
        **parameters,
        max_evaluations=max_evaluations,
        seed=seed,
    )

    runtime = perf_counter() - start

    if not is_valid_route(route, len(distance_matrix)):
        raise ValueError("Algorithm returned an invalid route.")

    if not np.isclose(
        distance,
        calculate_route_distance(route, distance_matrix),
    ):
        raise ValueError("Reported distance is incorrect.")

    if len(history) != max_evaluations:
        raise ValueError("Evaluation budget was not respected.")

    return {
        "seed": seed,
        "num_cities": len(distance_matrix),
        "best_distance": distance,
        "runtime_seconds": runtime,
        "evaluations": len(history),
        "best_route": route.tolist(),
        "history": history,
    }

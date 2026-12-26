"""
metrics.py

Evaluation metrics for comparing experimental bitstring distributions
against ideal baselines across quantum hardware architectures.
"""

from typing import Dict
import numpy as np


def normalize_counts(counts: Dict[str, int]) -> Dict[str, float]:
    """Convert raw measurement counts into a normalized probability distribution."""
    total_shots = sum(counts.values())
    if total_shots == 0:
        raise ValueError("Total shot count cannot be zero.")
    return {bitstring: count / total_shots for bitstring, count in counts.items()}


def hellinger_fidelity(
    exp_counts: Dict[str, int],
    ideal_counts: Dict[str, int],
) -> float:
    """
    Compute the classical Hellinger fidelity between experimental and ideal distributions.
    Returns a value in [0, 1], where 1.0 indicates an exact match.
    """
    p = normalize_counts(exp_counts)
    q = normalize_counts(ideal_counts)
    all_keys = set(p.keys()).union(q.keys())

    bc = sum(np.sqrt(p.get(k, 0.0) * q.get(k, 0.0)) for k in all_keys)
    return float(bc ** 2)


def total_variation_distance(
    exp_counts: Dict[str, int],
    ideal_counts: Dict[str, int],
) -> float:
    """
    Compute the Total Variation Distance (TVD) between two probability distributions.
    Returns a value in [0, 1], where 0.0 indicates an exact match.
    """
    p = normalize_counts(exp_counts)
    q = normalize_counts(ideal_counts)
    all_keys = set(p.keys()).union(q.keys())

    tvd = 0.5 * sum(abs(p.get(k, 0.0) - q.get(k, 0.0)) for k in all_keys)
    return float(tvd)


def ghz_success_probability(counts: Dict[str, int], num_qubits: int) -> float:
    """
    Compute the GHZ population probability: P(|0...0>) + P(|1...1>).
    """
    probs = normalize_counts(counts)
    zeros = "0" * num_qubits
    ones = "1" * num_qubits
    return float(probs.get(zeros, 0.0) + probs.get(ones, 0.0))


def shannon_entropy(counts: Dict[str, int]) -> float:
    """Compute the Shannon entropy (in bits) of a measurement distribution."""
    probs = normalize_counts(counts)
    return float(-sum(p * np.log2(p) for p in probs.values() if p > 0))


def summarize_benchmark(
    exp_counts: Dict[str, int],
    ideal_counts: Dict[str, int],
    num_qubits: int,
    circuit_depth: int,
    two_qubit_gates: int,
) -> Dict[str, float]:
    """
    Aggregate core hardware performance and compilation metrics into a single dictionary.
    """
    return {
        "num_qubits": num_qubits,
        "circuit_depth": circuit_depth,
        "two_qubit_gates": two_qubit_gates,
        "hellinger_fidelity": hellinger_fidelity(exp_counts, ideal_counts),
        "tvd": total_variation_distance(exp_counts, ideal_counts),
        "ghz_success_prob": ghz_success_probability(exp_counts, num_qubits),
        "entropy_bits": shannon_entropy(exp_counts),
    }
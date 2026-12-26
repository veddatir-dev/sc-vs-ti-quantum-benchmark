from typing import Dict, List, Tuple

import numpy as np
from qiskit import QuantumCircuit, transpile

BASIS_GATES: List[str] = ["rz", "sx", "x", "cx"]

CIRCUIT_NAMES: List[str] = [
    "ghz",
    "deutsch_jozsa",
    "toffoli_cascade",
    "iqft",
]

CIRCUIT_LABELS: Dict[str, str] = {
    "ghz": "GHZ",
    "deutsch_jozsa": "Deutsch-Jozsa",
    "toffoli_cascade": "Toffoli",
    "iqft": "IQFT",
}

CIRCUIT_LABELS_LONG: Dict[str, str] = {
    "ghz": "GHZ State (Local)",
    "deutsch_jozsa": "Deutsch-Jozsa (Star)",
    "toffoli_cascade": "Toffoli Cascade (Medium)",
    "iqft": "Inverse QFT (All-to-All)",
}

# 8-circuit validation matrix used in Tier 2 (IBM ibm_fez vs. IonQ forte-1 sim)
VALIDATION_CASES: List[Tuple[str, int]] = [
    ("ghz", 4),
    ("ghz", 6),
    ("deutsch_jozsa", 4),
    ("deutsch_jozsa", 6),
    ("toffoli_cascade", 4),
    ("toffoli_cascade", 6),
    ("iqft", 4),
    ("iqft", 6),
]

# 4-circuit physical QPU subset used in Tier 3 (IBM ibm_fez vs. IonQ Forte Enterprise)
REAL_4_CASES: List[Tuple[str, int]] = [
    ("ghz", 4),
    ("deutsch_jozsa", 4),
    ("deutsch_jozsa", 6),
    ("iqft", 4),
]


def build_ghz(n: int) -> QuantumCircuit:
    qc = QuantumCircuit(n, n, name=f"GHZ_{n}")
    qc.h(0)
    for i in range(n - 1):
        qc.cx(i, i + 1)
    qc.measure(range(n), range(n))
    return qc


def build_deutsch_jozsa(n: int) -> QuantumCircuit:
    """Star-topology balanced oracle: n-1 data qubits + 1 ancilla."""
    qc = QuantumCircuit(n, n - 1, name=f"DJ_{n}")
    anc = n - 1
    qc.x(anc)
    qc.h(range(n))
    for i in range(n - 1):
        qc.cx(i, anc)
    qc.h(range(n - 1))
    qc.measure(range(n - 1), range(n - 1))
    return qc


def build_toffoli_cascade(n: int) -> QuantumCircuit:
    """Overlapping Toffoli (CCX) logic cascade with sharp 2-state ideal distribution."""
    qc = QuantumCircuit(n, n, name=f"Toffoli_{n}")
    qc.h(0)
    qc.x(1)
    for i in range(n - 2):
        qc.ccx(i, i + 1, i + 2)
    qc.measure(range(n), range(n))
    return qc


def build_iqft(n: int) -> QuantumCircuit:
    """Fourier phase preparation + Inverse QFT (all-to-all dense, single sharp peak)."""
    qc = QuantumCircuit(n, n, name=f"IQFT_{n}")
    target_int = (1 << (n - 1)) + 1

    for j in range(n):
        qc.h(j)
        qc.rz(2.0 * np.pi * target_int / (2 ** (j + 1)), j)

    for i in range(n // 2):
        qc.swap(i, n - 1 - i)
    for j in range(n):
        for m in range(j):
            qc.cp(-np.pi / (2 ** (j - m)), m, j)
        qc.h(j)

    qc.measure(range(n), range(n))
    return qc


def get_circuit(name: str, n: int) -> QuantumCircuit:
    builders = {
        "ghz": build_ghz,
        "deutsch_jozsa": build_deutsch_jozsa,
        "toffoli_cascade": build_toffoli_cascade,
        "iqft": build_iqft,
    }
    if name not in builders:
        raise ValueError(f"Unknown circuit: {name}")
    return builders[name](n)


def build_suite(cases: List[Tuple[str, int]] = VALIDATION_CASES) -> List[QuantumCircuit]:
    return [get_circuit(name, n) for name, n in cases]


def get_logical_2q_count(qc: QuantumCircuit, seed: int = 42) -> int:
    tqc = transpile(qc, basis_gates=BASIS_GATES, optimization_level=1, seed_transpiler=seed)
    return int(tqc.count_ops().get("cx", 0))

# Superconducting vs. Trapped-Ion Quantum Architecture Benchmark

A reproducible benchmarking suite comparing **Superconducting (SC)** and **Trapped-Ion (TI)** quantum processors across local simulators, noisy backend models, and real QPU hardware (IBM Quantum, IonQ, and Open Quantum).

## Repository Structure

```text
sc-vs-ti-quantum-benchmark/
├── notebooks/
│   ├── 01_aer_scaling.ipynb          # Local Qiskit Aer scaling & ideal baselines
│   ├── 02_ibm_fez_ionq_sim.ipynb     # IBM Fez (SC) vs. IonQ Simulator (TI)
│   └── 03_real_qpu_comparison.ipynb  # Direct real-hardware QPU comparison
├── src/
│   ├── circuit.py                    # Benchmark circuit builders & transpilation helpers
│   └── metrics.py                    # Fidelity, TVD, and compilation overhead metrics
├── req.txt                           # Python dependencies
└── README.md
```

## Setup & Installation

1. **Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r req.txt
   ```

3. **Configure API credentials (optional for local Aer runs):**
   Set the required environment variables before launching Jupyter, or enter them securely via `getpass` when prompted in the notebooks:
   ```bash
   export IBM_QUANTUM_TOKEN="your_ibm_token"
   export IBM_QUANTUM_CRN="your_ibm_crn"
   export IONQ_API_KEY="your_ionq_api_key"
   export OPENQUANTUM_CLIENT_ID="your_client_id"
   export OPENQUANTUM_CLIENT_SECRET="your_client_secret"
   ```

## Usage

Run the notebooks sequentially to reproduce the full benchmark pipeline:

1. `01_aer_scaling.ipynb`: Establishes noiseless baselines and qubit-scaling behavior using `qiskit-aer`.
2. `02_ibm_fez_ionq_sim.ipynb`: Compares superconducting hardware (`ibm_fez`) against trapped-ion simulation models.
3. `03_real_qpu_comparison.ipynb`: Evaluates end-to-end execution fidelity, circuit depth overhead, and two-qubit gate counts across real QPUs.

## Security Note

No API keys or client secrets are stored in this repository. All notebooks read credentials dynamically from environment variables or interactive masked prompts (`getpass`).
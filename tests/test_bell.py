from qiskit_lab.bell import build_bell_circuit
from qiskit_aer.primitives import SamplerV2

def test_bell_circuit_has_two_qubits():
    qc = build_bell_circuit()
    assert qc.num_qubits == 2

def test_bell_circuit_only_measures_00_or_11():
    qc = build_bell_circuit()
    sampler = SamplerV2(seed=42)
    result = sampler.run([qc], shots=1000).result()
    counts = result[0].data.meas.get_counts()
    assert set(counts) == {'00', '11'}
    
from qiskit import QuantumCircuit
from qiskit_aer.primitives import SamplerV2

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

print(qc.draw())

sampler = SamplerV2(seed=42)
result = sampler.run([qc],
 shots=1000).result()
print(result[0].data.meas.get_counts())
import numpy as np
from braket.circuits import Circuit

def initialize_protocol(number_of_qubits):
    encoding_basis = np.random.randint(2, size=number_of_qubits)     # Alice basis (0=Z, 1=X)
    alice_states = np.random.randint(2, size=number_of_qubits)       # Alice bits
    measurement_basis = np.random.randint(2, size=number_of_qubits)  # Bob basis (0=Z, 1=X)
    return encoding_basis, alice_states, measurement_basis

def encode_qubits(number_of_qubits, alice_states, encoding_basis):
    circuit = Circuit()
    for i in range(number_of_qubits):
        if int(alice_states[i]) == 1:
            circuit.x(i)
        if int(encoding_basis[i]) == 1:
            circuit.h(i)
    return circuit

def measure_qubits(circuit, measurement_basis):
    for i in range(len(measurement_basis)):
        if int(measurement_basis[i]) == 1:
            circuit.h(i)
    return circuit

def filter_qubits(bits, encoding_basis, measurement_basis):
    bits = np.array(bits, dtype=int)
    encoding_basis = np.array(encoding_basis, dtype=int)
    measurement_basis = np.array(measurement_basis, dtype=int)
    keep = (encoding_basis == measurement_basis)
    return bits[keep]

def array_to_string(arr):
    return "".join(str(int(x)) for x in arr)

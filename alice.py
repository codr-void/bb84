import numpy as np
from braket.circuits import noises

from utils.bb84 import initialize_protocol, encode_qubits

BIT_FLIP_PROBABILITY = 0.1
NUMBER_OF_QUBITS = 12

# Alice chooses bits and bases
encoding_basis, alice_states, _ = initialize_protocol(NUMBER_OF_QUBITS)

# Alice encodes qubits
circuit = encode_qubits(NUMBER_OF_QUBITS, alice_states, encoding_basis)

# Simulate noisy quantum channel
noise = noises.BitFlip(probability=BIT_FLIP_PROBABILITY)
circuit.apply_gate_noise(noise)

# Save classical information for Bob
np.save("channel/alice_states.npy", alice_states)
np.save("channel/encoding_basis.npy", encoding_basis)

print("Alice: bits and bases prepared and sent.")

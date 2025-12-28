import numpy as np


class GolayCode:
    """
    Extended binary Golay code [24,12,8] in systematic form:
      codeword = [m (12 bits) | p (12 bits)]
      p = m * A  (mod 2)
    Decoding is done via brute-force syndrome table for all error patterns of weight <= 3.
    """

    # Parity submatrix A rows, 12-bit each, taken from a known Golay construction
    # (hex encodes 12 bits per row). See reference implementation notes. 
    _A_ROWS_HEX = [
        0x9F1, 0x4FA, 0x27D, 0x93E, 0xC9D, 0xE4E,
        0xF25, 0xF92, 0x7C9, 0x3E6, 0x557, 0xAAB
    ]

    def __init__(self):
        self.A = self._build_A()          # 12x12
        self.H = self._build_H()          # 12x24 parity-check: [A^T | I]
        self._syn_table = self._build_syndrome_table(max_weight=3)

    def _build_A(self) -> np.ndarray:
        A = np.zeros((12, 12), dtype=np.uint8)
        for r, hx in enumerate(self._A_ROWS_HEX):
            # Put bit0 as the rightmost parity bit; consistent internal choice
            for c in range(12):
                A[r, c] = (hx >> c) & 1
        return A

    def _build_H(self) -> np.ndarray:
        # For systematic G=[I|A], a valid parity-check is H=[A^T | I]
        AT = self.A.T.astype(np.uint8)                # 12x12
        I = np.eye(12, dtype=np.uint8)                # 12x12
        return np.concatenate([AT, I], axis=1)        # 12x24

    @staticmethod
    def _weight(x: np.ndarray) -> int:
        return int(np.sum(x))

    def encode(self, message12: np.ndarray) -> np.ndarray:
        m = np.array(message12, dtype=np.uint8).reshape(-1)
        if m.size != 12:
            raise ValueError("Golay encode expects exactly 12 bits.")
        p = (m @ self.A) % 2
        return np.concatenate([m, p]).astype(np.uint8)

    def syndrome(self, word24: np.ndarray) -> np.ndarray:
        r = np.array(word24, dtype=np.uint8).reshape(-1)
        if r.size != 24:
            raise ValueError("Syndrome expects 24 bits.")
        # s = H * r^T  (mod 2)
        s = (self.H @ r) % 2
        return s.astype(np.uint8)

    def _build_syndrome_table(self, max_weight: int = 3):
        """
        Map syndrome (12-bit) -> lowest-weight error pattern (24-bit) for weights <= max_weight.
        For Golay [24,12,8], errors up to 3 are correctable (unique syndromes for wt<=3).
        """
        table = {}

        def syn_key(s: np.ndarray) -> int:
            # Pack 12-bit syndrome into int key
            val = 0
            for i in range(12):
                val |= (int(s[i]) & 1) << i
            return val

        # weight 0
        e = np.zeros(24, dtype=np.uint8)
        table[syn_key(self.syndrome(e))] = e

        # weight 1..max_weight
        idx = list(range(24))
        # weight 1
        if max_weight >= 1:
            for i in idx:
                e = np.zeros(24, dtype=np.uint8)
                e[i] = 1
                k = syn_key(self.syndrome(e))
                if (k not in table) or (self._weight(e) < self._weight(table[k])):
                    table[k] = e
        # weight 2
        if max_weight >= 2:
            for i in range(24):
                for j in range(i + 1, 24):
                    e = np.zeros(24, dtype=np.uint8)
                    e[i] = 1
                    e[j] = 1
                    k = syn_key(self.syndrome(e))
                    if (k not in table) or (self._weight(e) < self._weight(table[k])):
                        table[k] = e
        # weight 3
        if max_weight >= 3:
            for i in range(24):
                for j in range(i + 1, 24):
                    for k3 in range(j + 1, 24):
                        e = np.zeros(24, dtype=np.uint8)
                        e[i] = 1
                        e[j] = 1
                        e[k3] = 1
                        k = syn_key(self.syndrome(e))
                        if (k not in table) or (self._weight(e) < self._weight(table[k])):
                            table[k] = e

        return table

    def decode_to_message(self, received24: np.ndarray) -> np.ndarray:
        """
        Correct up to 3 bit errors. Returns the corrected 12-bit message portion.
        """
        r = np.array(received24, dtype=np.uint8).reshape(-1)
        if r.size != 24:
            raise ValueError("Golay decode expects 24 bits.")

        s = self.syndrome(r)
        key = 0
        for i in range(12):
            key |= (int(s[i]) & 1) << i

        if key not in self._syn_table:
            raise ValueError("Decoding failed (syndrome not in table).")

        e = self._syn_table[key]
        corrected = (r ^ e).astype(np.uint8)
        return corrected[:12]

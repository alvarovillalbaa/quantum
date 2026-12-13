"""Optional numerical cross-checks, after guarded setup. No online data."""

from math import cos, isfinite, sin
from pathlib import Path
import sys

import lab
import satquma


def main():
    if Path(sys.prefix) != lab.ROOT / ".venv":
        raise SystemExit("use the guarded QUANTUM environment")
    import numpy as np
    import qutip as qt
    tree = lab.ROOT / ".external" / ("SatQuMA-" + satquma.COMMIT)
    sys.path.insert(0, str(tree))
    from key.protocols.key_efficient_BB84 import key_length, set_params

    # Compare independent optical projections against the one-pair formula.
    h, v = qt.basis(2, 0), qt.basis(2, 1)
    diagonal = qt.ket2dm((h + v).unit()) - qt.ket2dm((h - v).unit())
    for theta in (0.08, 0.20, 0.26, 0.32):
        for rho in (0, 0.5, 0.86):
            state = sum((1 + i*j*rho)/4 * qt.ket2dm(qt.tensor(
                cos(theta)*h + i*sin(theta)*v, cos(theta)*h + j*sin(theta)*v))
                        for i in (-1, 1) for j in (-1, 1))
            product = qt.expect(qt.tensor(diagonal, diagonal), state)
            if abs(product - lab.study.grader.physics(theta, rho, 1)) > 1e-12:
                raise ValueError("two-qubit expectation mismatch")
    print("12 two-qubit projections checked")

    # Fixed decoy settings and a constant channel, not Fig 5a reproduction.
    design = np.array([0.8, 0.75, 0.175, 0.69, 0.15])
    results = []
    for q in (0.005, 0.025, 0.08):
        params = set_params(Pec=1e-7, QBERI=q, ls=0, dt=16, mu3=0, time0pos=16,
                            Pap=0.001, FSeff=np.full(33, 1e-4), Npulse=500_000_000,
                            boundFunc="Chernoff", eps_c=1e-15, eps_s=1e-9,
                            num_zero=1e-10, errcorrFunc="Block", fEC=1.16, NoPass=1)
        bits, qber, *_ = key_length(design, params)
        if not (isfinite(bits) and bits >= 0 and 0 <= qber <= 1):
            raise ValueError("invalid decoy-state output")
        results.append(float(bits))
    if not results[0] > results[-1] or results != sorted(results, reverse=True):
        raise ValueError("expected decreasing modeled yield at fixed loss")
    print("SatQuMA constant-channel estimates in bits", results)


if __name__ == "__main__":
    main()

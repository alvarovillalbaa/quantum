"""QC-02. ML-DSA-65 transcript authentication costs for synthetic QKD."""

import math
from pathlib import Path
import statistics
import subprocess
import tempfile
import time


SIGNATURE_BYTES = 3309  # FIPS 204, Table 2


def delay_ms(rate_bps, pairs=1):
    """Two serialized signature payloads per exchange, no protocol headers."""
    if type(rate_bps) not in (int, float) or not math.isfinite(rate_bps) or rate_bps <= 0:
        raise ValueError("rate_bps must be finite and positive")
    if type(pairs) is not int or pairs < 0:
        raise ValueError("pairs must be a nonnegative integer")
    return 1000 * 8 * 2 * SIGNATURE_BYTES * pairs / rate_bps


def run(seed):
    """Deterministic costs, separate from the optional machine measurements."""
    return {
        "algorithm": "ML-DSA-65", "signature_bytes": SIGNATURE_BYTES,
        "rows": [dict(rate_bps=rate, pairs=n, serialization_ms=delay_ms(rate, n))
                 for rate in (100_000, 1_000_000, 100_000_000) for n in (1, 4)],
    }


def _invoke(*args, data=b"", wrong=False):
    start = time.perf_counter_ns()
    proc = subprocess.run(["openssl", *args], input=data, capture_output=True, timeout=10)
    elapsed_ms = (time.perf_counter_ns() - start) / 1e6
    if wrong:
        if proc.returncode != 1 or proc.stdout.strip() != b"Signature Verification Failure":
            raise RuntimeError("expected a specific rejection of the changed message")
    elif proc.returncode:
        raise RuntimeError(f"OpenSSL {args[0]} failed. Check ML-DSA-65 support and /dev/stdin.")
    return proc.stdout, elapsed_ms


def measure():
    """One local keypair, nine independent signatures, one wrong-message control."""
    version = _invoke("version")[0].decode().strip()
    private = _invoke("genpkey", "-algorithm", "ML-DSA-65")[0]
    public = _invoke("pkey", "-pubout", data=private)[0]
    signs, verifies = [], []
    with tempfile.TemporaryDirectory(prefix="qc02-") as directory:
        transcript = Path(directory) / "public-transcript"
        signature = Path(directory) / "signature"
        message = bytes(range(256)) * 4
        transcript.write_bytes(message)
        # OpenSSL requires a file for the raw message. Key material stays in pipes.
        common = ("-rawin", "-inkey", "/dev/stdin", "-in", transcript)
        verify = ("pkeyutl", "-verify", "-pubin", "-sigfile", signature, *common)
        for _ in range(9):
            payload, elapsed = _invoke("pkeyutl", "-sign", *common, data=private)
            if len(payload) != SIGNATURE_BYTES:
                raise RuntimeError("ML-DSA-65 signature size differs from FIPS 204")
            signs.append(elapsed)
            signature.write_bytes(payload)
            verifies.append(_invoke(*verify, data=public)[1])
        transcript.write_bytes(b"\x01" + message[1:])
        _invoke(*verify, data=public, wrong=True)
    return {
        "status": "measured", "openssl": version, "algorithm": "ML-DSA-65",
        "signature_bytes": len(payload), "transcript_bytes": len(message),
        "samples": len(signs), "roundtrip": True, "wrong_message_rejected": True,
        "sign_ms": statistics.median(signs), "verify_ms": statistics.median(verifies),
        "cli_sign_ms": signs, "cli_verify_ms": verifies,
    }

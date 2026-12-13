# QC-02 · Post-quantum authentication

When could authenticating a classical transcript delay the release of
modeled key material beyond a service deadline? Compare a scheduler that
reserves authentication time with one that overlooks the cost. Apply
the same release requirement to both.

Run from this directory with Python 3.12. The last command requires a
local OpenSSL supporting ML-DSA-65 and a POSIX host with `/dev/stdin`.

```sh
python3.12 -B -m unittest discover -s tests/unit
python3.12 -B -c 'import auth; print(auth.run(420067))'
python3.12 -B -c 'import auth; print(auth.measure())'
```

## Serialization experiment

Assume provisioned public keys, one complete signature per direction
and sequential transmission. [FIPS 204, Table 2](https://doi.org/10.6028/NIST.FIPS.204)
gives 3,309 bytes per ML-DSA-65 signature. For N pairs and R bits per second,
`delay_ms(R, N)` returns `1000 × 8 × 2 × 3309 × N / R` milliseconds. Thus
one pair requires 52.944 ms at 1 Mbps and 0.52944 ms at 100 Mbps.
The fixed scenario grid accepts a seed but uses no random numbers.

These are classical channel bytes. Never subtract them from quantum key
bits. The model omits certificates, framing, processing, congestion,
retransmission and propagation. Use remaining deadline slack after any
overlapping work. Zero pairs is a mathematical control only. Keep
zero-overhead comparisons separate from authenticated service outcomes.

## Local implementation measurement

`measure()` generates an ephemeral keypair and times nine sign/verify
round trips over one synthetic 1,024-byte transcript. All signatures must
match the specified length. Verification of a transcript with one bit
changed must return the expected OpenSSL rejection. Other command failures
abort the measurement. Key material travels through process pipes. Only the
public synthetic message and signature enter a private temporary directory,
which is removed on exit.

The output includes raw wall times and medians in milliseconds. Each
sample includes CLI startup, process transfer and file reads. Key generation
and writing the public signature are excluded. This local measurement
cannot estimate onboard CPU cost or establish implementation security.
The [experimental QKD authentication study](https://arxiv.org/abs/2009.04662)
motivates the workload. Our signature count is a modeling assumption.
Next, vary processing overlap and deadline slack on matched contact sets
while retaining a high-bandwidth control.

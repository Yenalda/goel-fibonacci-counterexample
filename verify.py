"""Verify the minimal-q counterexample to Goel's OQ2 using Python and PARI/GP."""

import argparse
import json
import math
from pathlib import Path
import subprocess


Q = 907
P = 267460633995778492840079265317348761912801643297542333638469399782439681956939280942159441
PERIOD = 1816
CERTIFICATES = Path(__file__).resolve().parent / 'certificates'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def first_return(modulus, target, *, limit=None):
    """First positive index at which the modular Fibonacci state meets target."""
    a, b = 0, 1
    if limit is None:
        limit = modulus * modulus
    for index in range(1, limit + 1):
        a, b = b, (a + b) % modulus
        if target(a, b):
            return index
    raise ValueError(f'No matching state modulo {modulus}')


def odd_primes_through(limit):
    return [q for q in range(3, limit + 1, 2)
            if all(q % d for d in range(2, math.isqrt(q) + 1))]


def factorizations():
    result = {}
    for line in (CERTIFICATES / 'factorizations.tsv').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        index, data = line.split('\t')
        index = int(index)
        require(index > 0 and index not in result, f'Invalid index {index}')
        pairs = [tuple(map(int, item.split(':'))) for item in data.split()]
        require(all(p >= 2 and e > 0 for p, e in pairs), f'Invalid factor at {index}')
        require(len(dict(pairs)) == len(pairs), f'Duplicate factor at {index}')
        result[index] = pairs
    return result


def gp_vector(data):
    if type(data) is int:
        return str(data)
    require(isinstance(data, list), 'Unexpected ECPP certificate entry')
    return '[' + ','.join(map(gp_vector, data)) + ']'


def check_primality(gp, primes, witness):
    certificate = json.loads((CERTIFICATES / 'p907-ecpp.json').read_text())
    require(certificate[0][0] == witness, 'ECPP certificate is for a different integer')
    # GP's isprime is a proven primality test. ispseudoprime is deliberately unused.
    commands = (
        f'factors = {gp_vector(sorted(primes))};\n'
        f'cert = {gp_vector(certificate)};\n'
        'if(!primecertisvalid(cert), print("invalid ECPP certificate"); quit(1));\n'
        'for(i = 1, #factors, if(!isprime(factors[i]), print("composite factor: ", factors[i]); quit(1)));\n'
        'print("checked ECPP and all prime factors"); quit(0);\n'
    )
    result = subprocess.run([gp, '-q', '-f', '-s', '64000000'], input=commands,
                            text=True, capture_output=True, check=True)
    require(result.stdout.strip() == 'checked ECPP and all prime factors' and not result.stderr,
            f'Unexpected PARI/GP response: {result.stdout} {result.stderr}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gp', default='gp', help='path to the PARI/GP executable')
    args = parser.parse_args()

    periods = {q: first_return(q, lambda a, b: a == 0 and b == 1)
               for q in odd_primes_through(Q) if q != 5}
    require(periods[Q] == PERIOD, 'Unexpected period for q = 907')
    require(1815 == 2 * Q + 1 == 3 * 5 * 11 * 11, 'Incorrect composite check')
    require(P % Q == 1, 'Incorrect witness congruence')
    require(first_return(P, lambda a, _: a == 0, limit=PERIOD) == PERIOD,
            'Unexpected witness rank')

    factors = factorizations()
    require(factors.keys() == set(periods.values()), 'Factorizations do not cover exactly the required periods')
    fibonacci = [0, 1]
    while len(fibonacci) <= max(factors):
        fibonacci.append(fibonacci[-2] + fibonacci[-1])
    for period, pairs in factors.items():
        require(math.prod(p ** e for p, e in pairs) == fibonacci[period],
                f'Incorrect factorization of F_{period}')

    primes = {p for pairs in factors.values() for p, _ in pairs}
    check_primality(args.gp, primes, P)
    hits = sorted((q, p) for q, period in periods.items() for p, _ in factors[period]
                  if p > 2 * q + 1 and p % q == 1)
    require(hits == [(Q, P)], f'Unexpected non-Sophie-Germain witnesses: {hits}')
    require([p for p, _ in factors[PERIOD] if p % Q == 1] == [P],
            'The witness is not unique at q = 907')
    print(f'Checked {len(periods)} primes q, {len(factors)} periods and {len(primes)} distinct prime factors.')
    print(f'The minimum q is {Q}, with unique witness p = {P}.')
    print(f'The period modulo q and rank modulo p are both {PERIOD}.')


if __name__ == '__main__':
    main()

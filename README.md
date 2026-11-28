# The smallest counterexample to Goel’s Fibonacci problem OQ2

**Yenalda, with AI assistance from Codex (OpenAI)** · 28 November 2026

Let $F_0=0$, $F_1=1$, and $F_{n+2}=F_{n+1}+F_n$. Write $\pi(q)$ for the period of $F_n$ modulo $q$ and $z(p)$ for the least positive $n$ such that $p\mid F_n$.

**Theorem.** The least odd prime $q\ne5$ admitting a prime $p\equiv1\pmod q$ with $p\ne2q+1$ and $z(p)\mid\pi(q)$ is $907$. For this $q$ there is exactly one prime $p\equiv1\pmod q$ with $z(p)\mid\pi(q)$, and $z(p)=\pi(q)=1816$. The prime is

```text
267460633995778492840079265317348761912801643297542333638469399782439681956939280942159441
```

Goel asks in OQ2 whether such a pair can exist. Baris (@b9r7s) had already reported a counterexample with $q=2837$ and $p=761882591401$. The contribution here is the exact minimum and uniqueness at that minimum. The Fibonacci factors used in the proof were obtained from the public factorization tables. [Goel, arXiv:2604.17847v3, §10](https://arxiv.org/html/2604.17847v3#S10) · [Baris](https://x.com/b9r7s) · [Fibonacci and Lucas factorization tables](https://mersennus.net/fibonacci/)

## Proof

The state update $(a,b)\mapsto(b,a+b)$ is invertible modulo any modulus, with inverse $(a,b)\mapsto(b-a,a)$. The period $\pi(q)$ is therefore the first positive return to $(0,1)$, and it is at most $q^2$.

Put $d=z(p)$. The recurrence gives $F_{d+r}\equiv F_{d+1}F_r\pmod p$ for each $r\ge0$, by induction from $r=0,1$. Invertibility implies $F_{d+1}\not\equiv0\pmod p$, since two successive zeros would force the initial state to be $(0,0)$. Primality of $p$ then gives $p\mid F_{d+r}$ if and only if $p\mid F_r$. Repeated subtraction of $d$, and the definition of $d$, yield $p\mid F_n$ if and only if $d\mid n$.

Thus, for each $q$, the complete list of candidates is obtained by factoring the single integer $F_{\pi(q)}$ and keeping its prime factors $p\equiv1\pmod q$. Such a $p$ is odd, since $q$ is odd and $2\not\equiv1\pmod q$. The multiplier $(p-1)/q$ is positive and even, so $p\ne2q+1$ is equivalent to $p>2q+1$.

The [verifier](verify.py) enumerates all 153 odd primes $q\le907$ other than 5 by trial division and computes the period for each one. It checks the 139 [factorizations](certificates/factorizations.tsv) by multiplying all prime powers back to their exact Fibonacci values and applying PARI/GP's proven `isprime` test to all 943 distinct factors. The complete filter returns only the pair in the theorem. At $q=907$ it finds that the displayed prime is the only factor congruent to 1 modulo 907, computes the exact rank by modular recurrence, and verifies a separate [ECPP certificate](certificates/p907-ecpp.json) for the prime. Completeness follows from the exact products and primality checks, so the proof places no search bound on $p$ and uses no conjecture from Goel’s paper. [PARI/GP documentation](https://pari.math.u-bordeaux.fr/doc.html)

## Consequence for the totient

Since $2\cdot907+1=1815=3\cdot5\cdot11^2$, the prime 907 is outside the Sophie Germain primes. Nevertheless, for every positive multiple $m$ of 1816, $p\mid F_m$. The formula for Euler's totient gives $p-1\mid\varphi(F_m)$, and $907\mid p-1$. Thus $0\in S(907)$ in Goel’s notation. This contradicts the reported absence of such primes through 50,000 in §§4 and 8, and the completeness claim preceding Table 1 in §8. For this $q$, the example satisfies the implication asserted by Conjecture 4.4. [Goel, §4](https://arxiv.org/html/2604.17847v3#S4) · [Goel, §8](https://arxiv.org/html/2604.17847v3#S8)

## Reproduction

With Python 3.9 or later and PARI/GP installed, run `python3 verify.py` in this directory. Use `--gp /path/to/gp` to select an executable explicitly. The verifier uses only the two included certificates and runs without a network connection. It was run with PARI/GP 2.17.4.

[Checks.lean](Checks.lean) independently proves the primality of $q$, the witness congruence and inequality, the return to $(0,1)$ at index 1816 modulo $q$, and the exact rank of $p$. The Python and PARI/GP verifier certifies the primality of $p$, the exact period, and the exhaustive minimality and uniqueness claims. To reproduce the Lean checks, run `lake env lean /path/to/Checks.lean` from a mathlib workspace. The checks passed on Lean 4.36.0 with [mathlib at `fc4f59e`](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842).

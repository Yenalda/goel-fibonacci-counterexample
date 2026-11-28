import Mathlib.Data.Nat.Fib.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.NormNum.Prime

namespace GoelFibonacci

def q : Nat := 907

def p : Nat :=
  267460633995778492840079265317348761912801643297542333638469399782439681956939280942159441

theorem q_prime : Nat.Prime q := by norm_num [q]

theorem witness_congruence : p % q = 1 ∧ 2 * q + 1 < p := by decide

theorem period_state : Nat.fib 1816 % q = 0 ∧ Nat.fib 1817 % q = 1 := by
  rw [Nat.fib_eq_fastFib]
  decide

theorem witness_divides : p ∣ Nat.fib 1816 := by
  rw [Nat.fib_eq_fastFib]
  decide

private theorem no_smaller_divisor : ¬ p ∣ Nat.fib 908 ∧ ¬ p ∣ Nat.fib 8 := by
  rw [Nat.fib_eq_fastFib]
  decide

set_option maxRecDepth 30000 in
set_option maxHeartbeats 4000000 in
private theorem proper_divisors : ∀ n : Fin 1816, n.val ∣ 1816 → n.val ∣ 908 ∨ n.val ∣ 8 := by
  decide

theorem witness_rank : p ∣ Nat.fib 1816 ∧ ∀ n, 0 < n → n < 1816 → ¬ p ∣ Nat.fib n := by
  refine ⟨witness_divides, ?_⟩
  intro n _ hn h
  let d := Nat.gcd n 1816
  have hd : d < 1816 := lt_of_le_of_lt (Nat.gcd_le_left _ (by omega)) hn
  have hp : p ∣ Nat.fib d := by
    rw [Nat.fib_gcd]
    exact Nat.dvd_gcd h witness_divides
  rcases proper_divisors ⟨d, hd⟩ (Nat.gcd_dvd_right _ _) with h₁ | h₂
  · exact no_smaller_divisor.1 (hp.trans (Nat.fib_dvd d 908 h₁))
  · exact no_smaller_divisor.2 (hp.trans (Nat.fib_dvd d 8 h₂))

end GoelFibonacci

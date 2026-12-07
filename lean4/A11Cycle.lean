import Std

/-!
# Algebraic certificates for complete A11 return words

This module formalizes the integer affine layer. A `Block` records the equation
`den * next = num * current + offset`. To apply these theorems to a Collatz
itinerary, the bridge formula and exact branch conditions must be established
separately. No theorem below asserts that an arbitrary block word is a legal
Collatz itinerary, and no unrestricted cycle-exclusion theorem is asserted.

The proofs use Lean's standard library only. Analytic logarithm estimates,
Laurent's theorem, the large descent computations and the published 2^71
verification are not formalized in this module.
-/

namespace A11Cycle

structure Block where
  den : Nat
  num : Nat
  offset : Nat
  deriving Repr, DecidableEq

def Realizes (f : Block) (u v : Nat) : Prop :=
  f.den * v = f.num * u + f.offset

def identity : Block := ⟨1, 1, 0⟩

/-- `compose f g` means apply `f` first, then `g`. -/
def compose (f g : Block) : Block :=
  ⟨f.den * g.den, f.num * g.num,
    g.num * f.offset + f.den * g.offset⟩

theorem realizes_identity (u : Nat) : Realizes identity u u := by
  simp [Realizes, identity]

theorem realizes_compose {f g : Block} {u v w : Nat}
    (hf : Realizes f u v) (hg : Realizes g v w) :
    Realizes (compose f g) u w := by
  change (f.den * g.den) * w =
    (f.num * g.num) * u + (g.num * f.offset + f.den * g.offset)
  change f.den * v = f.num * u + f.offset at hf
  change g.den * w = g.num * v + g.offset at hg
  calc
    (f.den * g.den) * w = f.den * (g.den * w) := Nat.mul_assoc _ _ _
    _ = f.den * (g.num * v + g.offset) := by rw [hg]
    _ = g.num * (f.den * v) + f.den * g.offset := by
      rw [Nat.mul_add]
      ac_rfl
    _ = g.num * (f.num * u + f.offset) + f.den * g.offset := by rw [hf]
    _ = (f.num * g.num) * u + (g.num * f.offset + f.den * g.offset) := by
      rw [Nat.mul_add]
      ac_rfl

/-- Aggregate an arbitrary finite word in chronological order. -/
def aggregate : List Block → Block
  | [] => identity
  | f :: fs => compose f (aggregate fs)

/-- A chain includes the endpoint, so an empty chain fixes its initial point. -/
def Chain : List Block → Nat → Nat → Prop
  | [], u, v => u = v
  | f :: fs, u, v => ∃ w, Realizes f u w ∧ Chain fs w v

theorem realizes_aggregate (fs : List Block) (u v : Nat)
    (h : Chain fs u v) : Realizes (aggregate fs) u v := by
  induction fs generalizing u v with
  | nil =>
    change u = v at h
    subst v
    exact realizes_identity u
  | cons f fs ih =>
    obtain ⟨w, hf, hs⟩ := h
    exact realizes_compose hf (ih w v hs)

/-- A positive offset at a positive fixed point forces denominator > numerator. -/
theorem positive_cycle_gap {f : Block} {u : Nat}
    (h : Realizes f u u) (hu : 0 < u) (hc : 0 < f.offset) :
    f.num < f.den := by
  change f.den * u = f.num * u + f.offset at h
  by_cases hle : f.den ≤ f.num
  · have hm := Nat.mul_le_mul_right u hle
    omega
  · omega

/-- Exact cyclic closure after writing the denominator as numerator + gap. -/
theorem cycle_closure {f : Block} {u delta : Nat}
    (h : Realizes f u u) (hdelta : f.den = f.num + delta) :
    delta * u = f.offset := by
  change f.den * u = f.num * u + f.offset at h
  rw [hdelta, Nat.add_mul] at h
  omega

theorem cycle_gap_divides_offset {f : Block} {u delta : Nat}
    (h : Realizes f u u) (hdelta : f.den = f.num + delta) :
    delta ∣ f.offset := by
  exact ⟨u, (cycle_closure h hdelta).symm⟩

/-- Closure for an entire finite return chain, not merely for a single edge. -/
theorem chain_cycle_closure (fs : List Block) (u delta : Nat)
    (h : Chain fs u u)
    (hdelta : (aggregate fs).den = (aggregate fs).num + delta) :
    delta * u = (aggregate fs).offset :=
  cycle_closure (realizes_aggregate fs u u h) hdelta

/-- Bridge offset recurrence, with the newly appended exponent's correction. -/
def bridgeOffset (ks : List Nat) : Nat × Nat :=
  ks.foldl (fun (hs : Nat × Nat) k =>
    (3 * hs.1 + (2 ^ (k - 1) - 1) * 2 ^ hs.2, hs.2 + k)) (0, 0)

theorem bridge_22 : bridgeOffset [2, 2] = (7, 4) := by decide
theorem bridge_3 : bridgeOffset [3] = (3, 3) := by decide
theorem bridge_25 : bridgeOffset [2, 5] = (63, 7) := by decide

/-- Exact low-valuation template data (ell, bridge) = (1,[2,2]). -/
def template0 : Block := ⟨32, 27, 7⟩
/-- Exact template data (ell, bridge) = (2,[3]). -/
def template1 : Block := ⟨32, 27, 6⟩
/-- Exact template data (ell, bridge) = (6,[2,5]). -/
def template2 : Block := ⟨8192, 6561, 2016⟩

/-- A fixed point equation with denominator-minus-numerator equal to five. -/
theorem same_template_fixed_point {b a j u : Nat}
    (h : b * u = a * u + j) (hgap : b = a + 5) :
    5 * u = j := by
  rw [hgap, Nat.add_mul] at h
  omega

/-- Neither of the first two base templates has an integer fixed point. -/
theorem template0_no_integer_fixed_point (u : Nat) :
    ¬ Realizes template0 u u := by
  simp only [Realizes, template0]
  omega

theorem template1_no_integer_fixed_point (u : Nat) :
    ¬ Realizes template1 u u := by
  simp only [Realizes, template1]
  omega

theorem template2_no_integer_fixed_point (u : Nat) :
    ¬ Realizes template2 u u := by
  simp only [Realizes, template2]
  omega

/-- The exceptional finite residual in the one-anomaly family is nonzero. -/
theorem exceptional_residual : 13226976 % 5077565 = 3071846 := by decide

theorem exceptional_not_divisible : ¬ (5077565 ∣ 13226976) := by decide

/-- Prime-only tests can miss a square-prime obstruction. -/
theorem prime_layer_example :
    1805 = 5 * 19 ^ 2 ∧ 95 ∣ 570 ∧ ¬ (361 ∣ 570) := by decide

/-- Algebraic one-anomaly elimination, given its geometric-sum identity.
`P` and `T` represent the two powers; this lemma does not assume or prove the
analytic estimates which exclude the infinite family. -/
theorem one_anomaly_identity (A b C e J K P T S : Int)
    (hS : (b - A) * S = P - T) :
    (b - A) * (C * J * S + K * P) =
      J * (e * P - C * T) + P * (J * (C - e) + (b - A) * K) := by
  calc
    (b - A) * (C * J * S + K * P) =
        C * J * ((b - A) * S) + (b - A) * K * P := by
      rw [Int.mul_add]
      ac_rfl
    _ = C * J * (P - T) + (b - A) * K * P := by rw [hS]
    _ = J * (e * P - C * T) + P * (J * (C - e) + (b - A) * K) := by
      simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,
        Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      omega

/-- A closed integer word forces divisibility of its eliminated residual.
The coprimality input is supplied explicitly as a Bezout identity. -/
theorem residual_divisibility {h W J delta power R x y : Int}
    (hidentity : h * W = J * delta + power * R)
    (hclosed : delta ∣ W)
    (hbezout : x * power + y * delta = 1) : delta ∣ R := by
  obtain ⟨k, hk⟩ := hclosed
  have hres : power * R = delta * (h * k - J) := by
    calc
      power * R = h * W - J * delta := by omega
      _ = h * (delta * k) - J * delta := by rw [hk]
      _ = delta * (h * k - J) := by
        rw [Int.mul_sub]
        have h1 : h * (delta * k) = delta * (h * k) := by ac_rfl
        have h2 : J * delta = delta * J := Int.mul_comm _ _
        rw [h1, h2]
  refine ⟨y * R + x * (h * k - J), ?_⟩
  calc
    R = (x * power + y * delta) * R := by rw [hbezout]; simp
    _ = x * (power * R) + delta * (y * R) := by
      rw [Int.add_mul]
      ac_rfl
    _ = x * (delta * (h * k - J)) + delta * (y * R) := by rw [hres]
    _ = delta * (y * R + x * (h * k - J)) := by
      rw [Int.mul_add]
      ac_rfl

end A11Cycle

module

public import Berg.Effect
public import Mathlib.LinearAlgebra.Dimension.Constructions
public import Mathlib.Algebra.BigOperators.Fin

@[expose] public section

noncomputable section
namespace Berg

/-- Ten listeners (one reference listener and nine indicators) crossed with four maps. -/
abbrev Listener := Option (Fin 9)
abbrev Cell := Listener × Fin 4
abbrev Block := Fin 4 ⊕ Fin 9

def pooled (z : Cell → ℝ) : Option (Fin 4) → Cell → ℝ
  | none => z
  | some k => fun t => if t.2 = k then 1 else 0

theorem pooled_rank (z : Cell → ℝ) (i j : Listener) (k : Fin 4)
    (hv : z (i,k) ≠ z (j,k)) :
    Module.finrank ℝ (Submodule.span ℝ (Set.range (pooled z))) = 5 := by
  suffices hin : LinearIndependent ℝ (pooled z) by
    rw [finrank_span_eq_card hin]
    simp
  rw [Fintype.linearIndependent_iff]
  intro w hw
  have ident (u : Listener) (v : Fin 4) : w none * z (u,v) + w (some v) = 0 := by
    have h := congrFun hw (u,v)
    simpa [Fintype.sum_option, Finset.sum_apply, pooled] using h
  have wn : w none = 0 := by
    have p : w none * (z (i,k) - z (j,k)) = 0 := by linarith [ident i k, ident j k]
    exact (mul_eq_zero.mp p).resolve_right (sub_ne_zero.mpr hv)
  rintro (_|v)
  · exact wn
  · simpa [wn] using ident i v

def blocked : Block → Cell → ℝ
  | .inl k => fun t => if t.2 = k then 1 else 0
  | .inr i => fun t => if t.1 = some i then 1 else 0

theorem block_value (w : Block → ℝ) (i : Listener) (k : Fin 4) :
    (∑ j, w j • blocked j) (i,k) =
      w (.inl k) + (match i with | none => 0 | some l => w (.inr l)) := by
  cases i <;> simp [Finset.sum_apply, Fintype.sum_sum_type, blocked]

theorem blocked_independent : LinearIndependent ℝ blocked := by
  rw [Fintype.linearIndependent_iff]
  intro w hw
  have h (k : Fin 4) : w (.inl k) = 0 := by
    simpa only [hw, Pi.zero_apply, add_zero] using (block_value w none k).symm
  rintro (k|i)
  · exact h k
  · simpa only [hw, Pi.zero_apply, h, zero_add] using (block_value w (some i) 0).symm

theorem blocked_rank :
    Module.finrank ℝ (Submodule.span ℝ (Set.range blocked)) = 13 := by
  rw [finrank_span_eq_card blocked_independent]
  simp

def adjusted (z : Cell → ℝ) : Option Block → Cell → ℝ
  | none => z
  | some j => blocked j

/-- A nonzero listener-by-map contrast excludes additive confounding of the covariate. -/
theorem adjusted_rank (z : Cell → ℝ) (i : Fin 9) (k l : Fin 4)
    (hv : z (some i,k) - z (some i,l) ≠ z (none,k) - z (none,l)) :
    Module.finrank ℝ (Submodule.span ℝ (Set.range (adjusted z))) = 14 := by
  suffices hin : LinearIndependent ℝ (adjusted z) by
    rw [finrank_span_eq_card hin]
    simp
  rw [Fintype.linearIndependent_iff]
  intro w hw
  let a := fun j => w (some j)
  have sum : w none • z + (∑ j, a j • blocked j) = 0 := by
    simpa [Fintype.sum_option, a, adjusted] using hw
  have ident (u : Listener) (v : Fin 4) :
      w none * z (u,v) + (a (.inl v) + (match u with
        | none => 0 | some m => a (.inr m))) = 0 := by
    rw [← block_value]
    exact congrFun sum (u,v)
  have wn : w none = 0 := by
    have eq : w none * ((z (some i,k) - z (some i,l)) - (z (none,k) - z (none,l))) = 0 := by
      linarith [ident (some i) k, ident (some i) l, ident none k, ident none l]
    exact (mul_eq_zero.mp eq).resolve_right (sub_ne_zero.mpr hv)
  rintro (_|j)
  · exact wn
  · apply (Fintype.linearIndependent_iff.mp blocked_independent) a
    simpa [wn] using sum

theorem residual_dimensions :
    Fintype.card Cell - 5 = 35 ∧ Fintype.card Cell - 13 = 27 ∧
    Fintype.card Cell - 14 = 26 ∧ 5 - 1 = (4:ℕ) ∧ 5 - 2 = (3:ℕ) := by
  simp [Cell, Listener]

/-- For unscaled covariance formed from centered rows, every projected variance is nonnegative. -/
theorem scatter_psd (x : Listener → Fin 4 → ℝ) (w : Fin 4 → ℝ) :
    0 ≤ ∑ j, ∑ k, w j * (∑ i, x i j * x i k) * w k := by
  have h : (∑ j, ∑ k, w j * (∑ i, x i j * x i k) * w k) =
      ∑ i, (∑ k, w k * x i k)^2 := by
    simp only [pow_two, Finset.mul_sum, Finset.sum_mul]
    rw [Finset.sum_comm (s := Finset.univ (α := Listener))]
    apply Finset.sum_congr rfl
    intro j _
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro k _
    ring
  rw [h]
  exact Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem paired_variance (x y : Listener → ℝ) :
    (∑ i, (y i - x i)^2) =
    (∑ i, x i^2) + (∑ i, y i^2) - 2 * (∑ i, x i * y i) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intros
  ring

/-- Two gain vectors can agree in their mean, one flat and one with a specified positive gain. -/
theorem heterogeneity {d : ℝ} (hd : 0 < d) :
    ∃ g : Fin 10 → ℝ, (∑ i, g i) / 10 = 0 ∧ g 0 = d ∧ 0 < g 0 := by
  refine ⟨fun i => if i = 0 then d else if i = 1 then -d else 0, ?_, by simp, by simpa⟩
  simp [Fin.sum_univ_succ]

theorem separate_equivalence {est radius margin : ℝ} (ws : margin ≤ radius)
    (ns : est - radius ≤ 0 ∧ 0 ≤ est + radius) :
    est - radius ≤ 0 ∧ 0 ≤ est + radius ∧
      ¬(-margin < est - radius ∧ est + radius < margin) := by
  exact ⟨ns.1, ns.2, by rintro ⟨_, _⟩; linarith⟩

end Berg

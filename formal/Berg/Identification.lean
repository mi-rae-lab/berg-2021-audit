module

public import Berg.Tail

@[expose] public section
noncomputable section
namespace Berg

/-- Conditional tail envelope. The probabilistic derivation is outside this Lean module. -/
def envelope : ℝ := (813/200) / (((813/200 + 8)/9)^9)

theorem ratio_bounds {m n : ℕ} (hm : 0 < m) (hn : 0 < n)
    (h : common ((m:ℝ)/n)) : 8*m < n ∧ n < 9*m := by
  obtain ⟨h₁,h₂⟩ := (all_integer_pairs hm hn).mp h
  omega

theorem unique_with_tail {m n : ℕ} {p : ℝ} (hm : 0 < m) (hn : 0 < n)
    (h : common ((m:ℝ)/n)) (hp : 15/2000 ≤ p) (bound : p^2 ≤ envelope^m) :
    m = 4 ∧ n = 35 := by
  have small : m < 8 := by
    by_contra! h8
    have a : (15/2000:ℝ)^2 ≤ p^2 := pow_le_pow_left₀ (by norm_num) hp 2
    have b : envelope^m ≤ envelope^8 :=
      pow_le_pow_of_le_one (by norm_num [envelope]) (by norm_num [envelope]) h8
    exact (not_lt_of_ge (a.trans (bound.trans b))) (by norm_num [envelope])
  obtain ⟨h₁,h₂⟩ := (all_integer_pairs hm hn).mp h
  have split : m = 1 ∨ m = 2 ∨ m = 3 ∨ m = 4 ∨ m = 5 ∨ m = 6 ∨ m = 7 := by omega
  rcases split with h | h | h | h | h | h | h <;> subst m <;> omega


theorem log_tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    y * (Real.log x - Real.log y) ≤ x - y := by
  have h := Real.log_le_sub_one_of_pos (div_pos hx hy)
  rw [Real.log_div hx.ne' hy.ne', le_sub_iff_add_le, le_div_iff₀ hy] at h
  linarith

def chernoffBase (x t : ℝ) := x / (((x+t)/(1+t))^(1+t))

theorem envelope_bound {x t : ℝ} (hl : 813/200 ≤ x) (hh : x ≤ 815/200) (ht : 8 ≤ t) :
    chernoffBase x t ≤ envelope := by
  let c : ℝ := 813/200
  let u := (c+8)/9
  let y := (x+t)/(1+t)
  have hx : 0 < x := by linarith
  have hc : 0 < c := by norm_num [c]
  have hu : 0 < u := by norm_num [u,c]
  have ht0 : 0 < t := by linarith
  have hy : 0 < y := by unfold y; positivity
  have hc' : c ≤ x := hl
  have hyc : y ≤ c := by
    rw [show y = (x+t)/(1+t) from rfl, div_le_iff₀ (by positivity)]
    unfold c
    linarith
  have hid : y * (1+t) = x+t := div_mul_cancel₀ _ (by positivity)
  have hid' : u*9 = c+8 := by unfold u; ring
  have e₁ := log_tangent hx hc
  have e₂ := log_tangent hu hy
  have e₃ := log_tangent (show (0:ℝ)<1 by norm_num) hy
  rw [Real.log_one] at e₃
  have e₄ := mul_le_mul_of_nonneg_left e₃ (show 0 ≤ t-8 by linarith)
  have e₅ := mul_le_mul_of_nonneg_right hyc
    (sub_nonneg.mpr ((Real.log_le_log_iff hc hx).mpr hc'))
  change x / y^(1+t) ≤ c/u^9
  rw [← Real.log_le_log_iff (by positivity) (by positivity),
    Real.log_div hx.ne' (by positivity), Real.log_div hc.ne' (by positivity),
    Real.log_rpow hy, Real.log_pow]
  rw [show ((9:ℕ) : ℝ) = 9 by norm_num]
  apply le_of_mul_le_mul_left _ hy
  linarith only [hid,hid',e₁,e₂,e₄,e₅]

/-- The only probabilistic input is the stated Chernoff inequality. -/
theorem unique_integer_reference {m n : ℕ} {p x : ℝ} (hm : 0 < m) (hn : 0 < n)
    (h : common ((m:ℝ)/n)) (hp : 15/2000 ≤ p)
    (hl : 813/200 ≤ x) (hh : x ≤ 815/200)
    (bound : p^2 ≤ chernoffBase x ((n:ℝ)/m)^m) :
    m = 4 ∧ n = 35 := by
  have ht : 8 ≤ (n:ℝ)/m := by
    rw [le_div_iff₀ (by positivity)]
    exact_mod_cast (ratio_bounds hm hn h).1.le
  apply unique_with_tail hm hn h hp
  have hx : 0 < x := by linarith
  exact bound.trans (pow_le_pow_left₀ (by unfold chernoffBase; positivity) (envelope_bound hl hh ht) m)

end Berg

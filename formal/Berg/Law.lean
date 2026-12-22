module

public import Berg.Three
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.MeasureTheory.Integral.IntegralEqImproper

@[expose] public section
noncomputable section
open Set Filter MeasureTheory
open scoped Topology
namespace Berg

/-- Exact integral and quantile properties for a continuous upper tail supported on x ≥ 0. -/
def reference (s d : ℝ → ℝ) : Prop :=
  ContinuousOn s (Ici 0) ∧ StrictAntiOn s (Ici 0) ∧
  (∀ x : ℝ, 0 < x → 0 < d x) ∧ IntegrableOn d (Ioi 0) ∧
  (∫ x in Ioi (0:ℝ), d x) = 1 ∧
  (∀ x : ℝ, 0 ≤ x → (∫ t in Ioi x, d t) = s x ∧
    (∫ t in (0:ℝ)..x, d t) = 1 - s x) ∧
  ∀ a : ℝ, 0 < a → a < 1 → ∃! c : ℝ, 0 ≤ c ∧ s c = a

def coordinate (m x : ℝ) := Real.sqrt (35/(35+m*x))
def jacobian (m x : ℝ) := (35*m)/(35+m*x)^2 / (2*coordinate m x)
def pdf (m : ℝ) (g : ℝ → ℝ) (x : ℝ) := g (coordinate m x) * jacobian m x

theorem variable_derivative {m x : ℝ} (hm : 0 < m) (hx : 0 ≤ x) :
    HasDerivAt (coordinate m) (-jacobian m x) x := by
  have h₁ : HasDerivAt (fun y => 35 + m*y) m x := by
    simpa using ((hasDerivAt_id' x).const_mul m).const_add (35:ℝ)
  have h₂ := (hasDerivAt_const x (35:ℝ)).fun_div h₁ (by dsimp; positivity)
  convert h₂.sqrt (by dsimp; positivity) using 1
  · rfl
  unfold jacobian coordinate
  ring

theorem reference_of_coordinate {m : ℝ} (hm : 0 < m) {g G : ℝ → ℝ}
    (hG : ∀ y : ℝ, HasDerivAt G (g y) y) (g₀ : G 0 = 0) (g₁ : G 1 = 1)
    (hg : ∀ y : ℝ, 0 < y → y < 1 → 0 < g y) :
    reference (fun x => G (coordinate m x)) (pdf m g) := by
  let S := fun x => G (coordinate m x)
  have one : S 0 = 1 := by simpa [S,coordinate] using g₁
  have derivS (x : ℝ) (h : 0 ≤ x) : HasDerivAt S (-pdf m g x) x := by
    simpa only [pdf, mul_neg] using!
      (hG (coordinate m x)).comp x (variable_derivative hm h)
  have derivN (x : ℝ) (h : 0 ≤ x) : HasDerivAt (-S) (pdf m g x) x := by
    simpa using (derivS x h).neg
  have density (x : ℝ) (h : 0 < x) : 0 < pdf m g x := by
    have hp : 0 < coordinate m x := by unfold coordinate; positivity
    have hl : coordinate m x < 1 := by
      rw [coordinate, Real.sqrt_lt (by positivity) zero_le_one, div_lt_iff₀ (by positivity)]
      nlinarith
    exact mul_pos (hg _ hp hl) (by unfold jacobian; positivity)
  have cont : ContinuousOn S (Ici 0) :=
    fun x hx => (derivS x hx).continuousAt.continuousWithinAt
  have anti : StrictAntiOn S (Ici 0) := by
    apply strictAntiOn_of_deriv_neg (convex_Ici _) cont
    intro x hx
    rw [interior_Ici] at hx
    rw [(derivS x (le_of_lt hx)).deriv]
    exact neg_neg_of_pos (density x hx)
  have limit : Tendsto S atTop (𝓝 0) := by
    have ht : Tendsto (fun x => 35 + m*x) atTop atTop :=
      tendsto_atTop_add_const_left _ _ (tendsto_id.const_mul_atTop hm)
    have hc : Tendsto (coordinate m) atTop (𝓝 0) := by
      simpa only [Real.sqrt_zero] using!
        ((tendsto_const_nhds (x := (35:ℝ))).div_atTop ht).sqrt
    simpa only [g₀] using! (hG 0).continuousAt.tendsto.comp hc
  have ln : Tendsto (-S) atTop (𝓝 0) := by simpa using! limit.neg
  have int : IntegrableOn (pdf m g) (Ioi 0) :=
    integrableOn_Ioi_deriv_of_nonneg (derivN 0 le_rfl).continuousAt.continuousWithinAt
      (fun x hx => derivN x (le_of_lt hx)) (fun x hx => (density x hx).le) ln
  have right (x : ℝ) (h : 0 ≤ x) : (∫ t in Ioi x, pdf m g t) = S x := by
    have ht := integral_Ioi_of_hasDerivAt_of_tendsto
      (derivN x h).continuousAt.continuousWithinAt
      (fun y hy => derivN y (h.trans (le_of_lt hy)))
      (int.mono_set (Ioi_subset_Ioi h)) ln
    simpa using ht
  refine ⟨cont,anti,density,int,(right 0 le_rfl).trans one,?_,?_⟩
  · intro x hx
    refine ⟨right x hx,?_⟩
    have left := intervalIntegral.integral_eq_sub_of_hasDerivAt (f := -S)
      (fun y hy => derivN y (show y ∈ Icc 0 x from by rwa [uIcc_of_le hx] at hy).1)
      ((intervalIntegrable_iff_integrableOn_Ioc_of_le hx).mpr (int.mono_set Ioc_subset_Ioi_self))
    change _ = 1 - S x
    rw [left, Pi.neg_apply, Pi.neg_apply, one]
    ring
  · intro a ha ha'
    obtain ⟨b,hb,hba⟩ := ((eventually_ge_atTop 0).and ((tendsto_order.mp limit).2 a ha)).exists
    obtain ⟨c,hc,eq⟩ := intermediate_value_Icc' hb (cont.mono Icc_subset_Ici_self)
      (show a ∈ Icc (S b) (S 0) from ⟨hba.le,one.symm ▸ ha'.le⟩)
    exact ⟨c, ⟨hc.1,eq⟩, fun y hy => anti.injOn hy.1 hc.1 (hy.2.trans eq.symm)⟩

theorem law_three : reference sf3 (pdf 3 (fun y => kernel3 y / integral3 1)) := by
  have pos : 0 < integral3 1 := lt_of_lt_of_le (by norm_num : 0 < (43/50:ℝ)^35/70)
    (lower3 (by norm_num : (43:ℝ)/50 ≤ 1))
  apply reference_of_coordinate (G := fun y => integral3 y / integral3 1) (by norm_num)
  · intro y
    have h : HasDerivAt integral3 (kernel3 y) y :=
      intervalIntegral.integral_hasDerivAt_right (kernel3Continuous.intervalIntegrable _ _)
        (kernel3Continuous.stronglyMeasurableAtFilter _ _) kernel3Continuous.continuousAt
    exact h.div_const _
  · simp [integral3]
  · exact div_self pos.ne'
  · intro y hy h
    have : 0 < 1-y^2 := by nlinarith
    unfold kernel3
    positivity

theorem law_four : reference sf35 (pdf 4 densityU) := by
  apply reference_of_coordinate (G := massU) (by norm_num) massDerivative
  · norm_num [massU]
  · norm_num [massU]
  · intro y hy h
    have : 0 < 1-y^2 := by nlinarith
    unfold densityU
    positivity

end Berg

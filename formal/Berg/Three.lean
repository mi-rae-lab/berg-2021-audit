module
public import Berg.Tail
@[expose] public section
noncomputable section
open Set MeasureTheory
namespace Berg
set_option maxHeartbeats 2000000

/- In the F(3,35) coordinate the second factor is a square root.
   Polynomial minorant on [0,.86] and tangent majorant on [0,1]. -/
def kernel3 (u : ℝ) := u^34 * Real.sqrt (1-u^2)
def integral3 (v : ℝ) := ∫ u in (0:ℝ)..v, kernel3 u
def sf3 (x : ℝ) := integral3 (Real.sqrt (35/(35+3*x))) / integral3 1

theorem kernel3Continuous : Continuous kernel3 := by unfold kernel3; fun_prop

theorem lower3 {v : ℝ} (hv : 43/50 ≤ v) : (43/50:ℝ)^35/70 ≤ integral3 v := by
  let a : ℝ := 43/50
  let f (u : ℝ) := u^35/70
  let g (u : ℝ) := u^34/2
  have hf (u : ℝ) : HasDerivAt f (g u) u := by
    convert ((hasDerivAt_id' u).pow 35).div_const 70 using 1
    unfold g
    norm_num
    ring
  have hg : Continuous g := by unfold g; fun_prop
  have ht : (∫ u in (0:ℝ)..a, g u) = (43/50:ℝ)^35/70 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => hf x) (hg.intervalIntegrable _ _)]
    norm_num [f,a]
  rw [← ht]
  have ha : 0 ≤ a := by norm_num [a]
  refine le_trans (intervalIntegral.integral_mono_on ha (hg.intervalIntegrable _ _)
    (kernel3Continuous.intervalIntegrable _ _) ?_) ?_
  · intro u hu
    have hu2 : u^2 ≤ (43/50:ℝ)^2 := pow_le_pow_left₀ hu.1 hu.2 2
    have hs := (Real.le_sqrt (by norm_num : (0:ℝ) ≤ 1/2) (by linarith : 0 ≤ 1-u^2)).mpr
      (by linarith)
    unfold g kernel3
    rw [div_eq_mul_one_div]
    exact mul_le_mul_of_nonneg_left hs (by positivity)
  · exact intervalIntegral.integral_mono_interval le_rfl ha hv
      (Filter.Eventually.of_forall (fun u => by change 0 ≤ kernel3 u; unfold kernel3; positivity))
      (kernel3Continuous.intervalIntegrable _ _)

theorem upper3 : integral3 1 ≤ (17:ℝ)/280 - 2/37 := by
  let f (u : ℝ) := (17/280)*u^35 - (2/37)*u^37
  let g (u : ℝ) := u^34 * (17/8 - 2*u^2)
  have hf (u : ℝ) : HasDerivAt f (g u) u := by
    have h := hasDerivAt_id' u
    convert ((h.pow 35).const_mul (17/280)).sub ((h.pow 37).const_mul (2/37)) using 1
    unfold g
    norm_num
    ring
  have hg : Continuous g := by unfold g; fun_prop
  have ht : (∫ u in (0:ℝ)..1, g u) = (17:ℝ)/280 - 2/37 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => hf x) (hg.intervalIntegrable _ _)]
    norm_num [f]
  rw [← ht]
  refine intervalIntegral.integral_mono_on zero_le_one (kernel3Continuous.intervalIntegrable _ _)
    (hg.intervalIntegrable _ _) ?_
  intro u hu
  have hu2 := pow_le_pow_left₀ hu.1 hu.2 2
  unfold kernel3 g
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [Real.sqrt_le_iff]
  constructor
  · linarith
  · nlinarith [sq_nonneg (2*u^2-15/8)]

theorem vowelPExcluded {x : ℝ} (hl : 813/200 ≤ x) (hh : x ≤ 815/200) :
    17/2000 < sf3 x := by
  have hd : 0 < 35+3*x := by linarith
  have hv : 43/50 ≤ Real.sqrt (35/(35+3*x)) := by
    rw [Real.le_sqrt (by norm_num) (by positivity), le_div_iff₀ hd]
    linarith
  have hpos := lt_of_lt_of_le (by norm_num : 0 < (43/50:ℝ)^35/70) (lower3 (by norm_num : (43:ℝ)/50 ≤ 1))
  unfold sf3
  rw [lt_div_iff₀ hpos]
  linarith only [lower3 hv, upper3]

end Berg

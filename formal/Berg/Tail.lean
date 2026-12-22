module

public import Berg.Effect
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section
noncomputable section
open Set
namespace Berg
set_option maxHeartbeats 2000000
set_option maxRecDepth 8000

/- F(4,35) reference law in coordinate u = sqrt(35/(35+4x)). -/
def densityU (u : ℝ) := 1295/2 * u^34 * (1-u^2)
def massU (u : ℝ) := u^35 * ((37-35*u^2)/2)
def z35 (x : ℝ) := 35/(35+4*x)
def sf35 (x : ℝ) := massU (Real.sqrt (z35 x))
def certificate (x : ℝ) := (z35 x)^35 * ((37-35*z35 x)/2)^2

theorem massDerivative (u : ℝ) : HasDerivAt massU (densityU u) u := by
  have h := hasDerivAt_id' u
  convert (h.pow 35).mul ((((h.pow 2).const_mul 35).const_sub 37).div_const 2) using 1
  · rfl
  unfold densityU
  simp only [Pi.pow_apply]
  ring

theorem massIntegral (u : ℝ) : (∫ t in (0:ℝ)..u, densityU t) = massU u := by
  have h : Continuous densityU := by unfold densityU; fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun x _ => massDerivative x)
    (h.intervalIntegrable 0 u)]
  norm_num [massU]

theorem normalizedU : (∫ t in (0:ℝ)..1, densityU t) = 1 := by
  rw [massIntegral]
  norm_num [massU]

theorem increasingU : StrictMonoOn massU (Icc 0 1) := by
  refine strictMonoOn_of_deriv_pos (convex_Icc _ _) (by unfold massU; fun_prop) ?_
  intro x hx
  rw [interior_Icc] at hx
  rw [(massDerivative x).deriv]
  have a := hx.1
  have b : 0 < 1 - x^2 := by nlinarith [hx.2]
  unfold densityU
  positivity

theorem coordinateU {x : ℝ} (hx : 0 ≤ x) : Real.sqrt (z35 x) ∈ Icc (0:ℝ) 1 := by
  refine ⟨Real.sqrt_nonneg _, Real.sqrt_le_one.mpr ?_⟩
  unfold z35
  exact (div_le_iff₀ (by positivity)).mpr (by linarith)

theorem sfContinuous : ContinuousOn sf35 (Ici 0) := by
  intro x hx
  change 0 ≤ x at hx
  have d : 35 + 4*x ≠ 0 := by positivity
  unfold sf35 massU z35
  fun_prop (disch := assumption)

theorem sfDecreases : StrictAntiOn sf35 (Ici 0) := by
  intro x hx y hy h
  change 0 ≤ x at hx
  change 0 ≤ y at hy
  apply increasingU (coordinateU hy) (coordinateU hx)
  unfold z35
  exact Real.sqrt_lt_sqrt (by positivity)
    (div_lt_div_of_pos_left (by norm_num) (by positivity) (by linarith))

theorem sfPositiveOrZero {x : ℝ} (hx : 0 ≤ x) : 0 ≤ sf35 x := by
  have h := increasingU.monotoneOn (left_mem_Icc.mpr zero_le_one) (coordinateU hx)
    (Real.sqrt_nonneg _)
  have h0 : massU 0 = 0 := by norm_num [massU]
  exact h0 ▸ h

theorem sfCertificate {x : ℝ} (hx : 0 ≤ x) : sf35 x ^ 2 = certificate x := by
  have hz : 0 ≤ z35 x := by unfold z35; positivity
  unfold sf35 massU certificate
  rw [mul_pow, ← pow_mul, mul_comm 35 2, pow_mul, Real.sq_sqrt hz]

theorem bracket {x l r : ℝ} (hx : 0 ≤ x) (hl : 0 ≤ l) (hr : 0 ≤ r)
    (a : l^2 < certificate x) (b : certificate x < r^2) :
    l < sf35 x ∧ sf35 x < r := by
  rw [← sfCertificate hx] at a b
  exact ⟨(sq_lt_sq₀ hl (sfPositiveOrZero hx)).mp a,
    (sq_lt_sq₀ (sfPositiveOrZero hx) hr).mp b⟩

theorem criticalBracket {l r a : ℝ} (hl : 0 ≤ l) (h : l ≤ r)
    (ha : 0 ≤ a) (u : certificate r < a^2) (v : a^2 < certificate l) :
    (∃! x : ℝ, 0 ≤ x ∧ sf35 x = a) ∧
    ∀ x : ℝ, 0 ≤ x → sf35 x = a → l < x ∧ x < r := by
  have hr := hl.trans h
  rw [← sfCertificate hr] at u
  rw [← sfCertificate hl] at v
  have hu := (sq_lt_sq₀ (sfPositiveOrZero hr) ha).mp u
  have hv := (sq_lt_sq₀ ha (sfPositiveOrZero hl)).mp v
  obtain ⟨c,hc,hca⟩ := intermediate_value_Icc' h
    (sfContinuous.mono (Icc_subset_Ici_self.trans (Ici_subset_Ici.mpr hl))) ⟨hu.le,hv.le⟩
  have hc0 := hl.trans hc.1
  refine ⟨⟨c, ⟨hc0,hca⟩,fun y hy => sfDecreases.injOn hy.1 hc0 (hy.2.trans hca.symm)⟩, ?_⟩
  intro x hx he
  rw [← he] at hu hv
  exact ⟨by by_contra! hh; exact hv.not_ge (sfDecreases.antitoneOn hx hl hh),
    by by_contra! hh; exact hu.not_ge (sfDecreases.antitoneOn hr hx hh)⟩

theorem criticalFive :
    (∃! x : ℝ, 0 ≤ x ∧ sf35 x = 1/20) ∧
    ∀ x : ℝ, 0 ≤ x → sf35 x = 1/20 →
    26414651861285/10000000000000 < x ∧ x < 26414651861286/10000000000000 := by
  apply criticalBracket <;> norm_num [certificate, z35]

theorem jointCnc :
    interior 1423 62 (1423/100) (4/35) ∧
    542928156175779151/1000000000000000000000000 < sf35 (1423/100) ∧ sf35 (1423/100) < 542928156175779152/1000000000000000000000000 ∧
    0/1000 < sf35 (1423/100) ∧ sf35 (1423/100) < 1/1000 := by
  have h : (542928156175779151:ℝ)/1000000000000000000000000 < sf35 (1423/100) ∧ sf35 (1423/100) < 542928156175779152/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointCncSQ :
    interior 921 51 (921/100) (4/35) ∧
    34170727714631505778/1000000000000000000000000 < sf35 (921/100) ∧ sf35 (921/100) < 34170727714631505779/1000000000000000000000000 ∧
    0/1000 < sf35 (921/100) ∧ sf35 (921/100) < 1/1000 := by
  have h : (34170727714631505778:ℝ)/1000000000000000000000000 < sf35 (921/100) ∧ sf35 (921/100) < 34170727714631505779/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointQuiet :
    interior 1241 59 (1241/100) (4/35) ∧
    2189217846069739182/1000000000000000000000000 < sf35 (1241/100) ∧ sf35 (1241/100) < 2189217846069739183/1000000000000000000000000 ∧
    0/1000 < sf35 (1241/100) ∧ sf35 (1241/100) < 1/1000 := by
  have h : (2189217846069739182:ℝ)/1000000000000000000000000 < sf35 (1241/100) ∧ sf35 (1241/100) < 2189217846069739183/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointQuietSQ :
    interior 1458 63 (1823/125) (4/35) ∧
    419034949620209114/1000000000000000000000000 < sf35 (1823/125) ∧ sf35 (1823/125) < 419034949620209115/1000000000000000000000000 ∧
    0/1000 < sf35 (1823/125) ∧ sf35 (1823/125) < 1/1000 := by
  have h : (419034949620209114:ℝ)/1000000000000000000000000 < sf35 (1823/125) ∧ sf35 (1823/125) < 419034949620209115/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointNoise :
    interior 964 52 (241/25) (4/35) ∧
    23037190413375099309/1000000000000000000000000 < sf35 (241/25) ∧ sf35 (241/25) < 23037190413375099310/1000000000000000000000000 ∧
    0/1000 < sf35 (241/25) ∧ sf35 (241/25) < 1/1000 := by
  have h : (23037190413375099309:ℝ)/1000000000000000000000000 < sf35 (241/25) ∧ sf35 (241/25) < 23037190413375099310/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointNoiseSQ :
    interior 812 48 (203/25) (4/35) ∧
    96566629698615844350/1000000000000000000000000 < sf35 (203/25) ∧ sf35 (203/25) < 96566629698615844351/1000000000000000000000000 ∧
    0/1000 < sf35 (203/25) ∧ sf35 (203/25) < 1/1000 := by
  have h : (96566629698615844350:ℝ)/1000000000000000000000000 < sf35 (203/25) ∧ sf35 (203/25) < 96566629698615844351/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

theorem jointVowels :
    interior 407 32 (407/100) (4/35) ∧
    8198310139815976507442/1000000000000000000000000 < sf35 (407/100) ∧ sf35 (407/100) < 8198310139815976507443/1000000000000000000000000 ∧
    15/2000 < sf35 (407/100) ∧ sf35 (407/100) < 17/2000 := by
  have h : (8198310139815976507442:ℝ)/1000000000000000000000000 < sf35 (407/100) ∧ sf35 (407/100) < 8198310139815976507443/1000000000000000000000000 := by
    apply bracket <;> norm_num [certificate, z35]
  refine ⟨by norm_num [interior, share], h.1, h.2, ?_, ?_⟩
  · exact lt_trans (by norm_num) h.1
  · exact lt_trans h.2 (by norm_num)

end Berg

module

public import Berg.Design
public import Mathlib.Analysis.Real.Sqrt

@[expose] public section

noncomputable section
namespace Berg

/-- A linear axis from pixel z (zero) to h (R). Both ticks and the two caps
    may move by at most e native pixels while retaining their respective order. -/
def barReading (R z h a b e t : ℝ) : Prop :=
  ∃ Z H A B : ℝ, H < Z ∧ A ≤ B ∧
    |Z - z| ≤ e ∧ |H - h| ≤ e ∧ |A - a| ≤ e ∧ |B - b| ≤ e ∧
    R * (Z - (A+B)/2) / (Z-H) = t

/-- Exact pointwise reachability on the scale. At the least feasible radius
    the two ticks can move together and the two caps in the opposite direction. -/
theorem bar_reading_iff {R z h a b e t : ℝ} (hr : 0 < R) (hz : h < z)
    (hab : a ≤ b) (ht : 0 ≤ t) (ht' : t ≤ R) :
    barReading R z h a b e t ↔ |t*(z-h) - R*(z-(a+b)/2)| ≤ 2*R*e := by
  constructor
  · rintro ⟨Z,H,A,B,hspan,_,dz,dh,da,db,v⟩
    rw [div_eq_iff (by linarith : Z-H ≠ 0)] at v
    obtain ⟨zl,zu⟩ := abs_le.mp dz
    obtain ⟨hl,hu⟩ := abs_le.mp dh
    obtain ⟨al,au⟩ := abs_le.mp da
    obtain ⟨bl,bu⟩ := abs_le.mp db
    have w := sub_nonneg.mpr ht'
    apply abs_le.mpr
    constructor
    · linarith only [v, mul_le_mul_of_nonneg_left zl w, mul_le_mul_of_nonneg_left hl ht,
        mul_le_mul_of_nonneg_left au hr.le, mul_le_mul_of_nonneg_left bu hr.le]
    · linarith only [v, mul_le_mul_of_nonneg_left zu w, mul_le_mul_of_nonneg_left hu ht,
        mul_le_mul_of_nonneg_left al hr.le, mul_le_mul_of_nonneg_left bl hr.le]
  · intro hgap
    let d := (t*(z-h) - R*(z-(a+b)/2))/(2*R)
    have hd : |d| ≤ e := by
      dsimp [d]
      rw [abs_div, abs_of_pos (by positivity : 0 < 2*R), div_le_iff₀ (by positivity)]
      exact hgap.trans_eq (mul_comm _ _)
    refine ⟨z+d,h+d,a-d,b-d,by linarith,by linarith,?_,?_,?_,?_,?_⟩
    · simpa using hd
    · simpa using hd
    · simpa using hd
    · simpa using hd
    · rw [div_eq_iff (by linarith : z+d-(h+d) ≠ 0)]
      dsimp [d]
      field_simp
      ring

/-- Fig. 3c at nominal twelve. Allow both endpoints of the printed 3.4 bin. -/
theorem noise_twelve_radius (e : ℝ) :
    (∃ t, 67/20 ≤ t ∧ t ≤ 69/20 ∧
      barReading 10 (1925/2) (1107/2) 810 (1717/2) e t) ↔ 1753/400 ≤ e := by
  constructor
  · rintro ⟨t,tl,tu,h⟩
    rw [bar_reading_iff (by norm_num) (by norm_num) (by norm_num)
      (by linarith) (by linarith)] at h
    linarith [(abs_le.mp h).2]
  · intro he
    refine ⟨67/20, le_rfl, by norm_num, ?_⟩
    rw [bar_reading_iff (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num), abs_le]
    constructor <;> linarith

/-- Fig. 3c at four. Test the entire stated rating range, including one. -/
theorem noise_four_radius (e : ℝ) :
    (∃ t, 1 ≤ t ∧ t ≤ 10 ∧
      barReading 10 (1925/2) (1107/2) 929 956 e t) ↔ 209/20 ≤ e := by
  constructor
  · rintro ⟨t,tl,tu,h⟩
    rw [bar_reading_iff (by norm_num) (by norm_num) (by norm_num)
      (by linarith) tu] at h
    linarith [(abs_le.mp h).2]
  · intro he
    refine ⟨1, le_rfl, by norm_num, ?_⟩
    rw [bar_reading_iff (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num), abs_le]
    constructor <;> linarith

/-- Ten complete pairs on a common linear scale, sample denominator nine. -/
def traceMean (x : Listener → ℝ) : ℝ := (∑ i, x i)/10

def centerTrace (x : Listener → ℝ) (i : Listener) : ℝ := x i - traceMean x

def traceSD (x : Listener → ℝ) : ℝ := Real.sqrt (∑ i, centerTrace x i ^ 2) / 3

/-- Centering removes the squared total divided by ten. -/
theorem trace_variance (x : Listener → ℝ) :
    9 * traceSD x ^ 2 = (∑ i, x i ^ 2) - (∑ i, x i)^2/10 := by
  have nn : 0 ≤ ∑ i, centerTrace x i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  unfold traceSD
  rw [div_pow, Real.sq_sqrt nn]
  have ex : (∑ i, centerTrace x i ^ 2) =
      ∑ i, (x i ^ 2 - 2 * traceMean x * x i + traceMean x ^ 2) := by
    apply Finset.sum_congr rfl
    intro i _
    unfold centerTrace
    ring
  rw [ex, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  simp [traceMean, Listener]
  ring

/-- The pixel gain y - x uses the lower setting's ordinate y first, since
    scores increase upwards. Only the five aggregate moments enter the variance. -/
theorem trace_gain_moments (x y : Listener → ℝ) (k : ℝ) :
    let gain := fun i => k * (y i - x i)
    traceMean gain = k * ((∑ i, y i) - (∑ i, x i))/10 ∧
    traceSD gain ^ 2 = k^2/9 * ((∑ i, x i^2) + (∑ i, y i^2) -
      2*(∑ i, x i * y i) - ((∑ i, y i) - (∑ i, x i))^2/10) := by
  intro gain
  have m : (∑ i, gain i) = k * ((∑ i, y i) - (∑ i, x i)) := by
    simp only [gain, ← Finset.mul_sum, Finset.sum_sub_distrib]
  have s : (∑ i, gain i^2) = k^2 * (∑ i, (y i - x i)^2) := by
    simp only [gain, mul_pow, Finset.mul_sum]
  refine ⟨by rw [traceMean, m], ?_⟩
  have v := trace_variance gain
  rw [m, s, paired_variance] at v
  linarith only [v]

/-- Sharp covariance-free limits on the sample SD of a paired difference.
    Dividing by the square root of ten gives the corresponding SE limits. -/
theorem trace_sd_bounds (x y : Listener → ℝ) :
    |traceSD x - traceSD y| ≤ traceSD (fun i => y i - x i) ∧
    traceSD (fun i => y i - x i) ≤ traceSD x + traceSD y := by
  have centered : centerTrace (fun i => y i - x i) =
      fun i => centerTrace y i - centerTrace x i := by
    funext i
    simp only [centerTrace, traceMean, Finset.sum_sub_distrib]
    ring
  have scale (u : Listener → ℝ) :
      Real.sqrt (∑ i, centerTrace u i ^ 2) = 3 * traceSD u := by
    unfold traceSD
    ring
  have identity (u : Listener → ℝ) : (∑ i, centerTrace u i ^ 2) = (3 * traceSD u)^2 := by
    rw [← scale, Real.sq_sqrt (Finset.sum_nonneg fun _ _ => sq_nonneg _)]
  have lo := Real.sum_mul_le_sqrt_mul_sqrt Finset.univ (centerTrace x) (centerTrace y)
  have hi := Real.sum_mul_le_sqrt_mul_sqrt Finset.univ (fun i => -centerTrace x i) (centerTrace y)
  simp only [neg_mul, Finset.sum_neg_distrib, neg_sq] at hi
  rw [scale, scale] at lo hi
  have pair := identity (fun i => y i - x i)
  rw [centered, paired_variance, identity, identity] at pair
  have nn (u : Listener → ℝ) : 0 ≤ traceSD u := by unfold traceSD; positivity
  constructor
  · apply (sq_le_sq₀ (abs_nonneg _) (nn _)).mp
    rw [sq_abs]
    linarith only [pair, lo]
  · apply (sq_le_sq₀ (nn _) (add_nonneg (nn _) (nn _))).mp
    linarith only [pair, hi]

/-- For matched changes with entrywise error at most b. If each of the two
    markers moves by at most three pixels, take b = 6 times the positive scale. -/
theorem trace_error_bounds (x y : Listener → ℝ) {b : ℝ}
    (hb : 0 ≤ b) (h : ∀ i, |y i - x i| ≤ b) :
    |traceMean y - traceMean x| ≤ b ∧
    |traceSD x - traceSD y| ≤ b * Real.sqrt (10/9) := by
  constructor
  · unfold traceMean
    rw [← sub_div, ← Finset.sum_sub_distrib, abs_div, abs_of_pos (by norm_num : (0:ℝ) < 10)]
    apply (div_le_iff₀ (by norm_num : (0:ℝ) < 10)).mpr
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    exact (Finset.sum_le_sum (fun i _ => h i)).trans_eq (by simp [Listener, mul_comm])
  · refine (trace_sd_bounds x y).1.trans ?_
    have sd : 0 ≤ traceSD (fun i => y i - x i) := by unfold traceSD; positivity
    apply (sq_le_sq₀ sd (by positivity)).mp
    rw [mul_pow, Real.sq_sqrt (by norm_num : 0 ≤ (10:ℝ)/9)]
    have sq : (∑ i, (y i - x i)^2) ≤ 10 * b^2 := by
      have hi (i : Listener) : (y i - x i)^2 ≤ b^2 :=
        sq_le_sq.mpr (by rw [abs_of_nonneg hb]; exact h i)
      exact (Finset.sum_le_sum (fun i _ => hi i)).trans_eq (by simp [Listener])
    have v := trace_variance (fun i => y i - x i)
    linarith only [v, sq, sq_nonneg (∑ i, (y i - x i))]

/-- The two marginal counts alone force an overlap for every matching of ten
    complete observations. No marker identities or distribution are needed. -/
theorem forced_gain (x y : Listener → ℝ) (L H : ℝ)
    (low : 5 ≤ (Finset.univ.filter fun i => x i ≤ L).card)
    (high : 6 ≤ (Finset.univ.filter fun i => H ≤ y i).card) :
    ∃ i, H - L ≤ y i - x i := by
  let s := Finset.univ.filter fun i => x i ≤ L
  let t := Finset.univ.filter fun i => H ≤ y i
  change 5 ≤ s.card at low
  change 6 ≤ t.card at high
  have total : (s ∪ t).card ≤ 10 := by
    simpa [Listener] using Finset.card_le_univ (s ∪ t)
  have count := Finset.card_union_add_card_inter s t
  have overlap : 0 < (s ∩ t).card := by omega
  obtain ⟨i,hi⟩ := Finset.card_pos.mp overlap
  obtain ⟨hs,ht⟩ := Finset.mem_inter.mp hi
  exact ⟨i, sub_le_sub (Finset.mem_filter.mp ht).2 (Finset.mem_filter.mp hs).2⟩

/-- Conditional on raw percentage bounds. The gain reaches at least 26
    and hence strictly exceeds a 25.5 percentage-point threshold. -/
theorem forced_gain_threshold (x y : Listener → ℝ)
    (low : 5 ≤ (Finset.univ.filter fun i => x i ≤ 19/2).card)
    (high : 6 ≤ (Finset.univ.filter fun i => 71/2 ≤ y i).card) :
    ∃ i, 26 ≤ y i - x i ∧ 51/2 < y i - x i := by
  obtain ⟨i,hi⟩ := forced_gain x y (19/2) (71/2) low high
  exact ⟨i, by linarith, by linarith⟩

end Berg

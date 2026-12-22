module

public import Berg.Tail

@[expose] public section
noncomputable section
namespace Berg

/-- Seven outcomes, rank-three hypothesis and 35 error degrees in Rao's approximation. -/
def raoScale : ℝ := Real.sqrt (437/53)
def raoError : ℝ := (65/2)*raoScale - 19/2
def raoRatio (x : ℝ) := raoError/(raoError + 21*x)
def lambdaRao (x : ℝ) := raoRatio x ^ raoScale

theorem rao_df : 287146/100000 < raoScale ∧ raoScale < 287147/100000 ∧
    83822/1000 < raoError ∧ raoError < 83824/1000 := by
  have lo : 287146/100000 < raoScale := by
    rw [raoScale, Real.lt_sqrt (by norm_num)]
    norm_num
  have hi : raoScale < 287147/100000 := by
    rw [raoScale, Real.sqrt_lt (by norm_num) (by norm_num)]
    norm_num
  unfold raoError
  exact ⟨lo,hi,by linarith,by linarith⟩

theorem rao_ratio {x : ℝ} (hl : 2775/1000 ≤ x) (hh : x ≤ 2785/1000) :
    589/1000 < raoRatio x ∧ raoRatio x < 590/1000 := by
  obtain ⟨_,_,l,u⟩ := rao_df
  have hd : 0 < raoError + 21*x := by linarith
  unfold raoRatio
  rw [lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor <;> linarith

theorem rao_lambda {x : ℝ} (hl : 2775/1000 ≤ x) (hh : x ≤ 2785/1000) :
    215/1000 < lambdaRao x ∧ lambdaRao x < (605/1000)^3 := by
  obtain ⟨ls,hs,_,_⟩ := rao_df
  obtain ⟨l,h⟩ := rao_ratio hl hh
  have ha : 0 < raoRatio x := by linarith
  have hb : raoRatio x ≤ 1 := by linarith
  unfold lambdaRao
  constructor
  · apply (pow_lt_pow_iff_left₀ (by norm_num) (by positivity) (by decide : (8:ℕ) ≠ 0)).mp
    rw [← Real.rpow_mul_natCast ha.le]
    have d : raoScale * ((8:ℕ):ℝ) ≤ ((23:ℕ):ℝ) := by push_cast; linarith
    apply lt_of_lt_of_le _ (Real.rpow_le_rpow_of_exponent_ge ha hb d)
    rw [Real.rpow_natCast]
    exact lt_trans (by norm_num) (pow_lt_pow_left₀ l (by norm_num) (by decide))
  · apply (pow_lt_pow_iff_left₀ (by positivity) (by norm_num) (by decide : (50:ℕ) ≠ 0)).mp
    rw [← Real.rpow_mul_natCast ha.le]
    have d : ((143:ℕ):ℝ) ≤ raoScale * ((50:ℕ):ℝ) := by push_cast; linarith
    apply lt_of_le_of_lt (Real.rpow_le_rpow_of_exponent_ge ha hb d) _
    rw [Real.rpow_natCast]
    exact lt_trans (pow_lt_pow_left₀ h ha.le (by decide)) (by norm_num)

theorem wilks_and_cube_root {x : ℝ} (hl : 2775/1000 ≤ x) (hh : x ≤ 2785/1000) :
    (215/1000 < lambdaRao x ∧ lambdaRao x < 225/1000) ∧
    (395/1000 < 1 - (lambdaRao x)^((3:ℝ)⁻¹) ∧
      1 - (lambdaRao x)^((3:ℝ)⁻¹) < 405/1000) := by
  obtain ⟨l,h⟩ := rao_lambda hl hh
  have hlp : 0 < lambdaRao x := by linarith
  let z := (lambdaRao x)^((3:ℝ)⁻¹)
  have hz : 0 ≤ z := by unfold z; positivity
  have he : z^3 = lambdaRao x := by
    simpa [z] using Real.rpow_inv_natCast_pow hlp.le (by decide : (3:ℕ) ≠ 0)
  have lo : 595/1000 < z := by
    apply (pow_lt_pow_iff_left₀ (by norm_num) hz (by decide : (3:ℕ) ≠ 0)).mp
    rw [he]
    linarith
  have hi : z < 605/1000 := by
    apply (pow_lt_pow_iff_left₀ hz (by norm_num) (by decide : (3:ℕ) ≠ 0)).mp
    rw [he]
    exact h
  unfold z at lo hi
  exact ⟨⟨l,by linarith⟩,by linarith,by linarith⟩

theorem wilks_F_share {x n : ℝ} (hl : 2775/1000 ≤ x) (hn : 835/10 ≤ n)
    (hh : n ≤ 845/10) : 405/1000 < share x (21/n) := by
  have hx : 0 < x := by linarith
  have hp : 0 < n := by linarith
  rw [df_identity hx (by norm_num) hp, lt_div_iff₀ (by positivity)]
  linarith

end Berg

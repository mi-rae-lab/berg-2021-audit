module

public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

@[expose] public section

noncomputable section
namespace Berg

/-- Partial variance fraction at positive F and ratio r = numerator df / error df. -/
def share (x r : ℝ) : ℝ := x*r/(1 + x*r)

/-- Hypothesis and residual sums h and s must belong to the very same F comparison. -/
theorem ss_identity {h s m n : ℝ} (hh : 0 < h) (hs : 0 < s) (hm : 0 < m) (hn : 0 < n) :
    share ((h/m)/(s/n)) (m/n) = h/(h+s) := by
  unfold share
  field_simp
  ring

theorem df_identity {x m n : ℝ} (hx : 0 < x) (hm : 0 < m) (hn : 0 < n) :
    share x (m/n) = (x*m)/(x*m+n) := by
  unfold share
  field_simp
  ring

theorem inverse_df {x m n e : ℝ} (hx : 0 < x) (hm : 0 < m) (hn : 0 < n)
    (he : e < 1) : share x (m/n) = e ↔ m = e*n/(x*(1-e)) := by
  rw [df_identity hx hm hn, div_eq_iff (by positivity), eq_div_iff (by
    have : 0 < 1 - e := by linarith
    positivity)]
  constructor <;> intro h <;> linarith

theorem scale_invariance {x m n k : ℝ} (hk : 0 < k) :
    share x ((k*m)/(k*n)) = share x (m/n) := by
  rw [mul_div_mul_left _ _ hk.ne']

theorem compare_to_odds {x r e : ℝ} (hx : 0 < x) (hr : 0 < r) (he : e < 1) :
    (e ≤ share x r ↔ e/(1-e) ≤ x*r) ∧
    (share x r ≤ e ↔ x*r ≤ e/(1-e)) := by
  have g : 0 < 1-e := by linarith
  have h : 0 < 1+x*r := by positivity
  unfold share
  rw [le_div_iff₀ h, div_le_iff₀ g, div_le_iff₀ h, le_div_iff₀ g]
  constructor <;> constructor <;> intro H <;> linarith

def fits (a b c d r : ℝ) : Prop :=
  ∃ x : ℝ, a ≤ x ∧ x ≤ b ∧ c ≤ share x r ∧ share x r ≤ d

/-- The interval is both necessary and sufficient, including ties on both ends. -/
theorem interval_iff {a b c d r : ℝ} (ha : 0 < a) (hab : a ≤ b)
    (hcd : c ≤ d) (hd : d < 1) (hr : 0 < r) :
    fits a b c d r ↔ c/(1-c)/b ≤ r ∧ r ≤ d/(1-d)/a := by
  have hc := hcd.trans_lt hd
  have hb := ha.trans_le hab
  rw [div_le_iff₀ hb, le_div_iff₀ ha]
  constructor
  · rintro ⟨x, hax, hxb, hlo, hhi⟩
    have hx := ha.trans_le hax
    have p := (compare_to_odds hx hr hc).1.mp hlo
    have q := (compare_to_odds hx hr hd).2.mp hhi
    constructor
    · rw [mul_comm]
      exact p.trans (mul_le_mul_of_nonneg_right hxb hr.le)
    · rw [mul_comm]
      exact (mul_le_mul_of_nonneg_right hax hr.le).trans q
  · rintro ⟨hl, hu⟩
    have order : c/(1-c) ≤ d/(1-d) := by
      rw [div_le_div_iff₀ (by linarith) (by linarith)]
      linarith
    let x := max a (c/(1-c)/r)
    have lo : a ≤ x := le_max_left _ _
    have hi : x ≤ b := by
      apply max_le hab
      rw [div_le_iff₀ hr, mul_comm]
      exact hl
    refine ⟨x, lo, hi, (compare_to_odds (ha.trans_le lo) hr hc).1.mpr ?_,
      (compare_to_odds (ha.trans_le lo) hr hd).2.mpr ?_⟩
    · exact (div_le_iff₀ hr).mp (le_max_right _ _)
    · apply (le_div_iff₀ hr).mp
      apply max_le
      · rw [le_div_iff₀ hr, mul_comm]
        exact hu
      · exact div_le_div_of_nonneg_right order hr.le

/-- f and e are printed hundredths as integers, enlarged by half a unit each way. -/
def row (f e r : ℝ) : Prop :=
  fits ((2*f-1)/200) ((2*f+1)/200) ((2*e-1)/200) ((2*e+1)/200) r

def interior (f e x r : ℝ) : Prop :=
  (2*f-1)/200 < x ∧ x < (2*f+1)/200 ∧
    (2*e-1)/200 < share x r ∧ share x r < (2*e+1)/200

theorem cnc_interval {r : ℝ} (hr : 0 < r) :
    row 1423 62 r ↔ 8200/73073 ≤ r ∧ r ≤ 200/1707 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem cnc_decision : ¬row 1423 62 (3/35) ∧ interior 1423 62 (1423/100) (4/35) := by
  rw [cnc_interval (by norm_num)]
  norm_num [interior, share]

theorem cnc_sq_interval {r : ℝ} (hr : 0 < r) :
    row 921 51 r ↔ 20200/182457 ≤ r ∧ r ≤ 20600/178577 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem cnc_sq_decision : ¬row 921 51 (3/35) ∧ interior 921 51 (921/100) (4/35) := by
  rw [cnc_sq_interval (by norm_num)]
  norm_num [interior, share]

theorem quiet_interval {r : ℝ} (hr : 0 < r) :
    row 1241 59 r ↔ 1800/15853 ≤ r ∧ r ≤ 23800/200961 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem quiet_decision : ¬row 1241 59 (3/35) ∧ interior 1241 59 (1241/100) (4/35) := by
  rw [quiet_interval (by norm_num)]
  norm_num [interior, share]

theorem quiet_sq_interval {r : ℝ} (hr : 0 < r) :
    row 1458 63 r ↔ 1000/8751 ≤ r ∧ r ≤ 5080/42559 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem quiet_sq_decision : ¬row 1458 63 (3/35) ∧ interior 1458 63 (14584/1000) (4/35) := by
  rw [quiet_sq_interval (by norm_num)]
  norm_num [interior, share]

theorem noise_interval {r : ℝ} (hr : 0 < r) :
    row 964 52 r ↔ 20600/187113 ≤ r ∧ r ≤ 4200/36613 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem noise_decision : ¬row 964 52 (3/35) ∧ interior 964 52 (964/100) (4/35) := by
  rw [noise_interval (by norm_num)]
  norm_num [interior, share]

theorem noise_sq_interval {r : ℝ} (hr : 0 < r) :
    row 812 48 r ↔ 152/1365 ≤ r ∧ r ≤ 19400/167169 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem noise_sq_decision : ¬row 812 48 (3/35) ∧ interior 812 48 (812/100) (4/35) := by
  rw [noise_sq_interval (by norm_num)]
  norm_num [interior, share]

theorem vowels_interval {r : ℝ} (hr : 0 < r) :
    row 407 32 r ↔ 2520/22331 ≤ r ∧ r ≤ 2600/21951 := by
  unfold row
  rw [interval_iff (by norm_num) (by norm_num) (by norm_num) (by norm_num) hr]
  norm_num

theorem vowels_decision : ¬row 407 32 (3/35) ∧ interior 407 32 (407/100) (4/35) := by
  rw [vowels_interval (by norm_num)]
  norm_num [interior, share]

theorem quiet_sq_center : share (1458/100) (4/35) < 125/200 := by
  norm_num [share]

def common (r : ℝ) : Prop :=
  row 1423 62 r ∧ row 921 51 r ∧ row 1241 59 r ∧ row 1458 63 r ∧
  row 964 52 r ∧ row 812 48 r ∧ row 407 32 r

theorem common_iff {r : ℝ} (hr : 0 < r) :
    common r ↔ 1000/8751 ≤ r ∧ r ≤ 4200/36613 := by
  unfold common
  rw [cnc_interval hr, cnc_sq_interval hr, quiet_interval hr, quiet_sq_interval hr,
    noise_interval hr, noise_sq_interval hr, vowels_interval hr]
  constructor
  · rintro ⟨_, _, _, ha, hb, _, _⟩
    exact ⟨ha.1, hb.2⟩
  · rintro ⟨h₁, h₂⟩
    repeat' constructor
    all_goals linarith

theorem common_integer {m : ℕ} (hm : 0 < m) : common (m/35) ↔ m = 4 := by
  rw [common_iff (by positivity)]
  constructor
  · rintro ⟨lo, hi⟩
    have L : 3 < m := by exact_mod_cast (show (3:ℝ) < m by linarith)
    have H : m < 5 := by exact_mod_cast (show (m:ℝ) < 5 by linarith)
    omega
  · rintro rfl
    norm_num

theorem all_integer_pairs {m n : ℕ} (hm : 0 < m) (hn : 0 < n) :
    common ((m:ℝ)/n) ↔ 1000*n ≤ 8751*m ∧ 36613*m ≤ 4200*n := by
  rw [common_iff (by positivity), div_le_div_iff₀ (by norm_num) (by positivity),
    div_le_div_iff₀ (by positivity) (by norm_num), mul_comm (m:ℝ), mul_comm (m:ℝ)]
  norm_cast

theorem arbitrarily_large {k : ℕ} (hk : 0 < k) : common (((4*k:ℕ):ℝ)/(35*k:ℕ)) := by
  rw [all_integer_pairs (by positivity) (by positivity)]
  omega

end Berg

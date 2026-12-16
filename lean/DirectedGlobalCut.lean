module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Data.Finset.Card
public import Lean.Elab.Tactic.Omega

@[expose] public section

open Finset
open scoped BigOperators

namespace DirectedGlobalCut

variable {V : Type*} [Fintype V] [DecidableEq V]

def between (w : V → V → ℕ) (A B : Finset V) : ℕ :=
  ∑ x ∈ A, ∑ y ∈ B, w x y

def cut (w : V → V → ℕ) (S : Finset V) : ℕ :=
  between w S (univ \ S)

def degree (w : V → V → ℕ) (v : V) : ℕ := ∑ y, w v y

theorem cut_delete (w : V → V → ℕ) {S : Finset V} {v : V} (hv : v ∈ S) :
    cut w (S.erase v) + ∑ y ∈ univ \ S, w v y =
      cut w S + ∑ x ∈ S.erase v, w x v := by
  have hc : (univ : Finset V) \ S.erase v = insert v (univ \ S) := by
    ext x
    by_cases h : x = v
    · subst x
      simp
    · simp [h]
  have hn : v ∉ (univ : Finset V) \ S := by simp [hv]
  have he := Finset.sum_erase_add S (fun x => ∑ y ∈ univ \ S, w x y) hv
  unfold cut between
  rw [hc]
  simp_rw [Finset.sum_insert hn]
  rw [Finset.sum_add_distrib]
  omega

theorem row_low (w : V → V → ℕ) (hunit : ∀ x y, w x y ≤ 1)
    (hdiag : ∀ x, w x x = 0) {S : Finset V} {v : V} (hv : v ∈ S)
    (hmin : cut w S ≤ cut w (S.erase v)) :
    degree w v ≤ 2 * (S.card - 1) := by
  have hd := cut_delete w hv
  have hcross : (∑ y ∈ univ \ S, w v y) ≤ ∑ x ∈ S.erase v, w x v := by omega
  have bound (T : Finset V) (f : V → ℕ) (h : ∀ x, f x ≤ 1) :
      (∑ x ∈ T, f x) ≤ T.card := by
    calc
      _ ≤ ∑ _x ∈ T, (1 : ℕ) := Finset.sum_le_sum (fun x _ => h x)
      _ = _ := by simp
  have hin := bound (S.erase v) (fun x => w v x) (hunit v)
  have hout := bound (S.erase v) (fun x => w x v) (fun x => hunit x v)
  have hsum := Finset.sum_erase_add S (w v) hv
  rw [hdiag, Nat.add_zero] at hsum
  have hu := Finset.sum_sdiff (f := w v) (Finset.subset_univ S)
  have hcard := Finset.card_erase_of_mem hv
  unfold degree
  omega

theorem degree_cut_identity (w : V → V → ℕ) (S : Finset V) :
    cut w S + between w S S = ∑ x ∈ S, degree w x := by
  unfold cut between degree
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun x _ => Finset.sum_sdiff (Finset.subset_univ S))

theorem cut_equiv (w u : V → V → ℕ) (S : Finset V)
    (hdeg : ∀ x, degree w x = degree u x)
    (hinside : between w S S = between u S S) :
    cut w S = cut u S := by
  have h₁ := degree_cut_identity w S
  have h₂ := degree_cut_identity u S
  simp_rw [hdeg] at h₁
  omega

omit [Fintype V] [DecidableEq V] in
theorem inside_symm (w : V → V → ℕ) (S : Finset V) :
    between (fun x y => w x y + w y x) S S = 2 * between w S S := by
  unfold between
  simp_rw [Finset.sum_add_distrib]
  have h : (∑ x ∈ S, ∑ y ∈ S, w y x) = ∑ x ∈ S, ∑ y ∈ S, w x y :=
    Finset.sum_comm
  rw [h]
  omega

theorem cut_equiv_of_skeleton (w u : V → V → ℕ) (S : Finset V)
    (hdeg : ∀ x, degree w x = degree u x)
    (hsym : ∀ x y, w x y + w y x = u x y + u y x) :
    cut w S = cut u S := by
  have hs : between (fun x y => w x y + w y x) S S =
      between (fun x y => u x y + u y x) S S := by
    unfold between
    simp_rw [hsym]
  rw [inside_symm, inside_symm] at hs
  exact cut_equiv w u S hdeg (by omega)

theorem global_small_row (w : V → V → ℕ) (hunit : ∀ x y, w x y ≤ 1)
    (hdiag : ∀ x, w x x = 0) {S : Finset V} {v : V} (hv : v ∈ S)
    (hmany : 1 < S.card)
    (hglobal : ∀ T : Finset V, T.Nonempty → T ≠ univ → cut w S ≤ cut w T) :
    degree w v ≤ 2 * (S.card - 1) := by
  apply row_low w hunit hdiag hv
  apply hglobal
  · rw [← Finset.card_pos, Finset.card_erase_of_mem hv]
    omega
  · intro heq
    have he : v ∈ S.erase v := by rw [heq]; exact Finset.mem_univ _
    exact Finset.notMem_erase v S he

theorem restrict_rows (w : V → V → ℕ) (S L : Finset V) (h : S ⊆ L) :
    cut (fun x y => if x ∈ L then w x y else 0) S = cut w S := by
  unfold cut between
  exact Finset.sum_congr rfl (fun x hx => by simp [h hx])

theorem cut_transpose (w : V → V → ℕ) (S : Finset V) :
    cut (fun x y => w y x) ((univ : Finset V) \ S) = cut w S := by
  have hc : (univ : Finset V) \ (univ \ S) = S := by
    ext x
    simp
  unfold cut between
  rw [hc, Finset.sum_comm]

def separates (S : Finset V) (s t : V) : Prop := s ∈ S ∧ t ∉ S

omit [Fintype V] [DecidableEq V] in
theorem fixed_root_hit (S : Finset V) (r t : V)
    (h : (r ∈ S ∧ t ∉ S) ∨ (r ∉ S ∧ t ∈ S)) :
    separates S r t ∨ separates S t r := by
  rcases h with a | b
  · exact Or.inl a
  · exact Or.inr ⟨b.2, b.1⟩

theorem pair_witness (w : V → V → ℕ) (S T : Finset V) (s t : V)
    (hglobal : cut w S ≤ cut w T) (hS : separates S s t)
    (hp : ∀ U : Finset V, separates U s t → cut w T ≤ cut w U) :
    cut w T = cut w S :=
  Nat.le_antisymm (hp S hS) hglobal

end DirectedGlobalCut

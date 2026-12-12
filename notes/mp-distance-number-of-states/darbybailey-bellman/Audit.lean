import Consequence
open Trees

-- The first contract writes the sum and pointwise substitution directly.
theorem merged_total_lower_bound (t : Tree) (es : List Nat) (parent : Nat → Nat)
    (one : es ≠ []) (unique : es.Nodup)
    (ordered : ∀ i ∈ es, parent i < i) :
    (es.length - 1) * score t (fun x => x) ≤
      (es.map (fun i => score t (fun x => if x = i then parent i else x))).sum := by
  have h := merger t es one unique parent ordered
  rw [Nat.sub_mul, Nat.one_mul]
  exact Nat.sub_le_iff_le_add.mpr h

theorem safe_contract (t : Tree) (es : List Nat) (parent : Nat → Nat)
    (k : Nat) (unique : es.Nodup) (ordered : ∀ i ∈ es, parent i < i)
    (gap : score t id = es.length + k)
    (ub : ∀ i ∈ es, score t (fun x => if x = i then parent i else x) + 1 ≤ es.length + k)
    (more : k < es.length) :
    ∃ i ∈ es, score t (fun x => if x = i then parent i else x) + 1 = es.length + k := by
  rw [← gap] at ub ⊢
  exact safe_merge t es unique parent ordered k gap ub more

#print axioms merged_total_lower_bound
#print axioms safe_contract

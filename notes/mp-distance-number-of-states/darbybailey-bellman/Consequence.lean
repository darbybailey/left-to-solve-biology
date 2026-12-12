import Merger

namespace Trees

/-- Number of single merges that leave the second score strictly below C-1. -/
def lost (u : Nat → Nat) (C : Nat) (L : List Nat) :=
  total L (fun i => if u i + 1 < C then 1 else 0)

theorem price (L : List Nat) (u : Nat → Nat) (C : Nat)
    (h : ∀ i ∈ L, u i + 1 ≤ C) :
    total L u + L.length + lost u C L ≤ L.length * C := by
  have e := extend L (fun i => u i + (1 + if u i + 1 < C then 1 else 0))
    (fun _ => C) (by
      intro i hi
      have hh := h i hi
      split <;> omega)
  rw [plus, plus, const_sum, const_sum] at e
  unfold lost
  omega

theorem count_lost (t : Tree) (L : List Nat) (ne : L ≠ []) (nd : L.Nodup)
    (parent : Nat → Nat) (good : ∀ i ∈ L, parent i < i)
    (k : Nat) (distance : score t id = L.length + k)
    (bounded : ∀ i ∈ L, score t (change parent i) + 1 ≤ score t id) :
    lost (fun i => score t (change parent i)) (score t id) L ≤ k := by
  have h := merger t L ne nd parent good
  have e := price L (fun i => score t (change parent i)) (score t id) bounded
  omega

theorem safe_merge (t : Tree) (L : List Nat) (nd : L.Nodup)
    (parent : Nat → Nat) (good : ∀ i ∈ L, parent i < i)
    (k : Nat) (distance : score t id = L.length + k)
    (bounded : ∀ i ∈ L, score t (change parent i) + 1 ≤ score t id)
    (many : k < L.length) :
    ∃ i ∈ L, score t (change parent i) + 1 = score t id := by
  have ne : L ≠ [] := by intro e; simp [e] at many
  have h := count_lost t L ne nd parent good k distance bounded
  apply Classical.byContradiction
  intro hno
  have he : lost (fun i => score t (change parent i)) (score t id) L = L.length := by
    unfold lost
    have e := eqall L (fun i => if score t (change parent i) + 1 < score t id then 1 else 0)
      (fun _ => 1) (by
        intro i hi
        have w := bounded i hi
        have q : score t (change parent i) + 1 ≠ score t id := fun he => hno ⟨i,hi,he⟩
        rw [if_pos (show score t (change parent i) + 1 < score t id by omega)])
    rw [const_sum] at e
    simpa using e
  omega

#print axioms count_lost
#print axioms safe_merge
end Trees

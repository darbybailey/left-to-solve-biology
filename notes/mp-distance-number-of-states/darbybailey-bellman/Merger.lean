import Std

/- Unit-cost parsimony under one-at-a-time downward relabellings.
   States are natural numbers. No bound on the number of leaves is used. -/
namespace Trees

def delta (x y : Nat) : Nat := if x = y then 0 else 1

def total (L : List Nat) (u : Nat → Nat) := (L.map u).sum

theorem extend (L : List Nat) (u v : Nat → Nat) (h : ∀ i ∈ L, u i ≤ v i) :
    total L u ≤ total L v := by
  induction L with
  | nil => simp [total]
  | cons a l ih =>
    have h0 := h a (by simp)
    have h1 := ih (fun i hi => h i (by simp [hi]))
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

theorem plus (L : List Nat) (u v : Nat → Nat) :
    total L (fun i => u i + v i) = total L u + total L v := by
  induction L with
  | nil => simp [total]
  | cons a l ih => simp only [total, List.map_cons, List.sum_cons] at *; omega

theorem eqall (L : List Nat) (u v : Nat → Nat) (h : ∀ i ∈ L, u i = v i) :
    total L u = total L v := by
  unfold total
  rw [List.map_congr_left h]

theorem zeroTotal (L : List Nat) : total L (fun _ => 0) = 0 := by
  induction L with
  | nil => rfl
  | cons x l ih => simp [total] at ih ⊢; exact ih

theorem single (L : List Nat) (u : Nat → Nat) (i : Nat) (h : i ∈ L)
    (hn : L.Nodup) (hz : ∀ j ∈ L, i ≠ j → u j = 0) : total L u = u i := by
  induction L with
  | nil => simp at h
  | cons a l ih =>
    obtain ⟨na,nd⟩ := List.nodup_cons.mp hn
    rcases List.mem_cons.mp h with ha|hi
    · subst i
      have e := eqall l u (fun _ => 0) (fun j hj => hz j (by simp [hj]) (by intro e; exact na (e.symm ▸ hj)))
      rw [zeroTotal] at e
      simp [total] at e ⊢
      exact e
    · have e := ih hi nd (fun j hj => hz j (by simp [hj]))
      have w := hz a (by simp) (by intro q; exact na (q ▸ hi))
      simp [total,w] at e ⊢
      exact e

theorem least {P : Nat → Prop} (h : ∃ n, P n) : ∃ a, P a ∧ ∀ b, P b → a ≤ b := by
  classical
  obtain ⟨n,hn⟩ := h
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases q : ∃ b, P b ∧ b < n
    · obtain ⟨b,hb,lt⟩ := q
      exact ih b lt hb
    · exact ⟨n,hn,fun b hb => Nat.le_of_not_gt (fun lt => q ⟨b,hb,lt⟩)⟩

def Low (L : List Nat) (p : Nat → Nat) (a : Nat) :=
    a ∈ L ∧ ∀ i ∈ L, p a ≤ p i

theorem low_exists (L : List Nat) (ne : L ≠ []) (p : Nat → Nat) :
    ∃ a, Low L p a := by
  obtain ⟨j,hj⟩ := List.exists_mem_of_ne_nil L ne
  obtain ⟨_,⟨i,hi,rfl⟩,hm⟩ := least (P:=fun n => ∃ k ∈ L, p k = n) ⟨_,j,hj,rfl⟩
  exact ⟨i,hi,fun k hk => hm _ ⟨k,hk,rfl⟩⟩

theorem better_at (L : List Nat) (u v : Nat → Nat) (h : ∀ i ∈ L, u i ≤ v i)
    (a : Nat) (ha : a ∈ L) :
    total L u + v a ≤ total L v + u a := by
  induction L with
  | nil => simp at ha
  | cons x l ih =>
    have h0 := h x (by simp)
    have h1 : ∀ i ∈ l, u i ≤ v i := fun i hi => h i (by simp [hi])
    rcases List.mem_cons.mp ha with ha|ha
    · subst a
      have e := extend l u v h1
      simp only [total,List.map_cons,List.sum_cons] at *
      omega
    · have e := ih h1 ha
      simp only [total,List.map_cons,List.sum_cons] at *
      omega

/- Delete a minimum on each side. Any potential of oscillation at most
   one is nonexpansive in the substitution cost after this deletion. -/
theorem trim (L : List Nat) (f p q : Nat → Nat)
    (osc : ∀ x y, f x ≤ f y + 1)
    {a b : Nat} (ha : Low L p a) (hb : Low L q b) :
    total L (fun i => f (p i)) + f (q b) ≤
    total L (fun i => delta (p i) (q i)) + total L (fun i => f (q i)) + f (p a) := by
  let u := fun i => f (p i)
  let v := fun i => delta (p i) (q i) + f (q i)
  have h : ∀ i ∈ L, u i ≤ v i := by
    intro i _
    dsimp [u,v,delta]
    split
    · rename_i eq; rw [eq]; omega
    · have := osc (p i) (q i); omega
  rw [← plus]
  change total L u + f (q b) ≤ total L v + f (p a)
  by_cases hlt : p a < q b
  · have d : delta (p a) (q a) = 1 := by
      have := hb.2 a ha.1
      simp [delta, show p a ≠ q a by omega]
    have e := better_at L u v h a ha.1
    have := osc (q b) (q a)
    simp only [v,u,d] at e ⊢
    omega
  by_cases hgt : q b < p a
  · have d : delta (p b) (q b) = 1 := by
      have := ha.2 b hb.1
      simp [delta, show p b ≠ q b by omega]
    have e := better_at L u v h b hb.1
    have := osc (p b) (p a)
    simp only [v,u,d] at e ⊢
    omega
  · have e := extend L u v h
    rw [show q b = p a by omega]
    omega

theorem has_min (f : Nat → Nat) : ∃ a, ∀ x, f a ≤ f x := by
  obtain ⟨_,⟨a,rfl⟩,hm⟩ := least (P:=fun n => ∃ k, f k = n) ⟨_,0,rfl⟩
  exact ⟨a,fun i => hm _ ⟨i,rfl⟩⟩

noncomputable def arg (f : Nat → Nat) := Classical.choose (has_min f)
theorem opt (f : Nat → Nat) : ∀ i, f (arg f) ≤ f i := Classical.choose_spec (has_min f)

inductive Tree where
  | tip (x : Nat)
  | fork (l r : Tree)

noncomputable def minimum (f : Nat → Nat) := f (arg f)
noncomputable def bell : Tree → (Nat → Nat) → Nat → Nat
  | .tip x, c, p => delta p (c x)
  | .fork l r, c, p => minimum (fun x => delta p x + (bell l c x + bell r c x))
noncomputable def score (t : Tree) (c : Nat → Nat) := minimum (bell t c)

theorem oscillation (t : Tree) (c : Nat → Nat) (p q : Nat) :
    bell t c p ≤ bell t c q + 1 := by
  cases t with
  | tip x => simp only [bell,delta]; split <;> split <;> omega
  | fork l r =>
    let f := fun s x => delta s x + (bell l c x + bell r c x)
    change minimum (f p) ≤ minimum (f q) + 1
    have e := opt (f p) (arg (f q))
    unfold minimum
    dsimp only [f] at *
    have h : ∀ x y, delta x y ≤ 1 := by intro x y; simp [delta]; split <;> omega
    have := h p (arg (f q))
    dsimp only [f] at this
    omega
def change (parent : Nat → Nat) (i x : Nat) := if x = i then parent i else x

theorem const_sum (L : List Nat) (x : Nat) : total L (fun _ => x) = L.length * x := by
  induction L with
  | nil => simp [total]
  | cons y l ih =>
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul] at *
    omega

theorem leaf_min (L : List Nat) (nd : L.Nodup) (parent : Nat → Nat)
    (good : ∀ i ∈ L, parent i < i) (x b : Nat)
    (hb : Low L (fun i => change parent i x) b) :
    total L (fun i => delta (change parent i x) x) = delta (change parent b x) x := by
  by_cases hx : x ∈ L
  · have e : b = x := by
      have h := hb.2 x hx
      apply Classical.byContradiction; intro ne
      simp [change,Ne.symm ne] at h
      have := good x hx
      omega
    subst b
    apply single L _ x hx nd
    intro j _ ne
    simp [change,delta,ne]
  · have h : ∀ i ∈ L, delta (change parent i x) x = 0 := by
      intro i hi
      have hne : x ≠ i := by intro e; exact hx (e.symm ▸ hi)
      simp [delta, change, hne]
    rw [eqall L _ (fun _ => 0) h,zeroTotal,h b hb.1]

theorem bundle (t : Tree) (L : List Nat) (nd : L.Nodup) (parent : Nat → Nat)
    (good : ∀ i ∈ L, parent i < i) (p : Nat → Nat) (a : Nat) (ha : Low L p a) :
    total L (fun i => bell t id (p i)) ≤
    total L (fun i => bell t (change parent i) (p i)) + bell t id (p a) := by
  have ne : L ≠ [] := by intro h; have := ha.1; simp [h] at this
  induction t generalizing p a with
  | tip x =>
    let q := fun i => change parent i x
    obtain ⟨b,hb⟩ := low_exists L ne q
    have e := trim L (bell (.tip x) id) p q (oscillation _ _) ha hb
    have z : total L (fun i => bell (.tip x) id (q i)) = bell (.tip x) id (q b) :=
      leaf_min L nd parent good x b hb
    rw [z] at e
    change total L (fun i => bell (.tip x) id (p i)) ≤
      total L (fun i => delta (p i) (q i)) + bell (.tip x) id (p a)
    omega
  | fork l r il ir =>
    let f := fun i x => delta (p i) x +
      (bell l (change parent i) x + bell r (change parent i) x)
    let q := fun i => arg (f i)
    obtain ⟨b,hb⟩ := low_exists L ne q
    let g := bell (.fork l r) id
    have e := trim L g p q (oscillation _ _) ha hb
    have left := il q b hb
    have right := ir q b hb
    have hpoint : ∀ x, g x ≤ bell l id x + bell r id x := by
      intro x
      have h := opt (fun y => delta x y + (bell l id y + bell r id y)) x
      change g x ≤ delta x x + (bell l id x + bell r id x) at h
      simpa [delta] using h
    let h := fun x => bell l id x + bell r id x
    have minb : total L (fun i => g (q i)) + h (q b) ≤
          total L (fun i => h (q i)) + g (q b) :=
      better_at L _ _ (fun i _ => hpoint (q i)) b hb.1
    dsimp only [h] at minb
    rw [plus] at minb
    change total L (fun i => g (p i)) ≤
      total L (fun i => delta (p i) (q i) +
      (bell l (change parent i) (q i) + bell r (change parent i) (q i))) + g (p a)
    rw [plus, plus]
    omega

theorem merger (t : Tree) (L : List Nat) (ne : L ≠ []) (nd : L.Nodup)
    (parent : Nat → Nat) (good : ∀ i ∈ L, parent i < i) :
    L.length * score t id ≤ total L (fun i => score t (change parent i)) + score t id := by
  let p := fun i => arg (bell t (change parent i))
  obtain ⟨a,ha⟩ := low_exists L ne p
  have h := bundle t L nd parent good p a ha
  have e := better_at L (fun _ => score t id) (fun i => bell t id (p i))
    (fun i _ => opt (bell t id) (p i)) a ha.1
  rw [const_sum] at e
  change L.length * score t id ≤ total L (fun i => bell t (change parent i) (p i)) + score t id
  omega

#print axioms merger
end Trees

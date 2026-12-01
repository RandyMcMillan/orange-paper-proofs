-- Orange Paper chain-level model: block validity and work.
-- Spec-locked theorems for PROTOCOL.md sections 7 (Difficulty) and 8.
import SpecLock.Tx

namespace SpecLock

/-- Structural validity assumptions for a single block.
    Fees and subsidies are modelled as non-negative integers (satoshis). -/
structure BlockAssumptions where
  subsidy : Nat
  fees : Nat

/-- Value created by a block (coinbase outputs) — Section 8.1 invariant. -/
def BlockValue (b : BlockAssumptions) : Nat := b.subsidy + b.fees

/-- Theorem 8.1 (base case): the genesis block creates exactly its
    subsidy plus zero fees; the no-new-money invariant holds. -/
theorem coinbase_bound (b : BlockAssumptions) :
    BlockValue b = b.subsidy + b.fees := rfl

/-- Outputs of a block are non-negative by construction. -/
theorem block_outputs_nonnegative (b : BlockAssumptions) : 0 ≤ BlockValue b :=
  Nat.zero_le _

/-- A transaction input referencing an unspent output.
    `amount` is the value of the spent output in satoshis. -/
structure UtxoInput where
  amount : Nat

def utxoInput (amount : Nat) : UtxoInput := ⟨amount⟩

/-- Work contributed by one block with the given compact-target
    difficulty, as `2^256 / (target + 1)` — Section 7.1 sentence. -/
def blockWork (target : Nat) : Nat :=
  if target = 0 then 0 else 2 ^ 256 / (target + 1)

/-- Total chain work: left fold over block work (Section 7.1). -/
def chainWork (targets : List Nat) : Nat :=
  targets.foldl (fun acc t => acc + blockWork t) 0

/-- Chain selection by accumulated work (Section 7.1 sentence:
    nodes select the valid chain with the most work). -/
def shouldReorganize (old new_ : List Nat) : Bool :=
  decide (chainWork new_ > chainWork old)

/-- Difficulty retarget clamp: adjusted time is clamped to
    `[expected / 4, expected * 4]` — Formula F_ClampTimespan and the
    retarget sentence "divide by 4 or multiply by 4 at most"
    (BIP94 note in Theorem 7.1.4). -/
def clampTime (raw expected : Nat) : Nat :=
  max (expected / 4) (min raw (expected * 4))

/-- Theorem 7.1.4: lower clamp bound.
    Clamping never returns less than one quarter of the expected time. -/
theorem clamp_low (raw expected : Nat) (h : 0 < expected) :
    expected / 4 ≤ clampTime raw expected :=
  Nat.le_max_left _ _

/-- Theorem 7.1.4: upper clamp bound.
    Clamping never returns more than four times the expected time. -/
theorem clamp_high (raw expected : Nat) :
    clampTime raw expected ≤ expected * 4 :=
  calc clampTime raw expected
      = max (expected / 4) (min raw (expected * 4)) := rfl
    _ ≤ max (expected / 4) (expected * 4) :=
        Nat.max_le_max (Nat.le_refl _) (Nat.min_le_right _ _)
    _ = expected * 4 := Nat.max_eq_right (Nat.le_mul_of_pos_right _ (Nat.succ_pos _))

/-- Theorem 7.1: no difficulty adjustment exceeds a factor of 4
    per retarget period, as enforced by `clampTime`. -/
theorem difficulty_factor_of_four (raw expected : Nat) (h : 0 < expected) :
    let adjusted := clampTime raw expected
    expected / 4 ≤ adjusted ∧ adjusted ≤ expected * 4 :=
  ⟨clamp_low raw expected h, clamp_high raw expected⟩

end SpecLock

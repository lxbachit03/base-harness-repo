Require Import Types.

(* Declarative membership, with no executable search or Boolean guard. *)
Definition matches (a : authority) (o : order) (q : request) : Prop :=
  state a = Active /\ job q = task a /\ worker q = owner o /\
  stamp o = epoch a /\ version q = stamp o /\
  verb q = op o /\ op o = action a /\
  site q = dest o /\ dest o = target a /\ result o = None.

Definition valid_submission (a : authority) (l : ledger) (q : request) : Prop :=
  exists o, In o l /\ key o = ref q /\ matches a o q.

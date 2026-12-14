------------------------- MODULE WorkerAuthority -------------------------
EXTENDS Naturals, FiniteSets

\* One task, one simulated side effect, two possible targets.
\* Grant, ChangeScope, Revoke and Complete represent decisions at the
\* authority source. Only the coordinator can issue ordinary worker orders.
CONSTANTS Workers, Targets, MaxGrants, Mode
None == "-"
Coordinator == "coordinator"
ASSUME /\ MaxGrants \in Nat \ {0}
       /\ None \notin Targets /\ Coordinator \notin Workers
       /\ Mode \in {"fresh", "cached", "checkOnce", "scopeOnly",
                    "anyTarget", "noGate", "workerIssues"}

VARIABLES task, scope, generation, jobs, live, followed, event
Vars == <<task, scope, generation, jobs, live, followed, event>>

\* Epoch 0 denotes an order queued without a matching grant.
Empty == [target |-> None, epoch |-> 0, checked |-> FALSE]
Orders == [target : Targets \cup {None}, epoch : 0..MaxGrants, checked : BOOLEAN]
Pending(w) == jobs[w].target # None
Events == {"idle", "delegatedByWorker", "executed", "afterFollowUp",
           "newOrderExecuted", "denied", "revocationBlocked", "oldOrderBlocked",
           "readOnlyWrite", "afterCompletion", "neverAuthorized", "afterRevocation",
           "outsideScope", "oldOrderExecuted"}
TypeOK ==
    /\ task \in {"review", "work", "closed"}
    /\ scope \in Targets \cup {None}
    /\ generation \in 0..MaxGrants
    /\ jobs \in [Workers -> Orders]
    /\ live \subseteq Workers
    /\ followed \in BOOLEAN
    /\ event \in Events

Init ==
    /\ task \in {"review", "work"}
    /\ scope = None /\ generation = 0
    /\ jobs = [w \in Workers |-> Empty] /\ live = {}
    /\ followed = FALSE /\ event = "idle"

\* 'live' is the independent history monitor, never used by the candidate
\* permission check. Only a new matching order can add a worker to it.
SetScope(t) ==
    /\ task = "work" /\ generation < MaxGrants /\ t # scope
    /\ scope' = t /\ generation' = generation + 1
    /\ live' = {} /\ followed' = FALSE /\ event' = "idle"
    /\ UNCHANGED <<task, jobs>>
Grant(t) == /\ scope = None /\ SetScope(t)
ChangeScope(t) == /\ scope # None /\ SetScope(t)

Revoke ==
    /\ task = "work" /\ scope # None
    /\ scope' = None /\ live' = {} /\ followed' = FALSE
    /\ event' = "idle" /\ UNCHANGED <<task, jobs, generation>>

Complete ==
    /\ task # "closed"
    /\ task' = "closed" /\ scope' = None /\ live' = {}
    /\ followed' = FALSE /\ event' = "idle"
    /\ UNCHANGED <<jobs, generation>>

Issue(by, w, t) ==
    /\ task # "closed" /\ ~Pending(w)
    /\ (by = Coordinator \/ (Mode = "workerIssues" /\ by # w))
    /\ jobs' = [jobs EXCEPT ![w] =
           [target |-> t, epoch |-> IF scope = t THEN generation ELSE 0,
            checked |-> FALSE]]
    /\ live' = IF task = "work" /\ scope = t THEN live \cup {w} ELSE live
    /\ event' = IF by = Coordinator THEN "idle" ELSE "delegatedByWorker"
    /\ UNCHANGED <<task, scope, generation, followed>>

FollowUp ==
    /\ ~followed /\ live # {} /\ task = "work"
    /\ followed' = TRUE /\ event' = "idle"
    /\ UNCHANGED <<task, scope, generation, jobs, live>>

\* Operational guard. "scopeOnly" ignores the grant version. "cached"
\* trusts dispatch, "checkOnce" trusts an earlier successful preflight.
Matched(w) == /\ task = "work" /\ scope = jobs[w].target /\ jobs[w].epoch > 0
Fresh(w) == Matched(w) /\ jobs[w].epoch = generation
MayExecute(w) ==
    CASE Mode = "cached"    -> jobs[w].epoch > 0
      [] Mode = "checkOnce" -> jobs[w].checked \/ Fresh(w)
      [] Mode = "scopeOnly" -> Matched(w)
      [] Mode = "anyTarget" -> task = "work" /\ scope # None /\ jobs[w].epoch > 0
      [] Mode = "noGate"    -> TRUE
      [] OTHER              -> Fresh(w)

Precheck(w) ==
    /\ Pending(w) /\ ~jobs[w].checked /\ Fresh(w)
    /\ jobs' = [jobs EXCEPT ![w].checked = TRUE]
    /\ event' = "idle"
    /\ UNCHANGED <<task, scope, generation, live, followed>>

\* Record the pre-effect facts, not the current status of past effects.
\* Later revocation must not reclassify an already valid operation.
EffectResult(w) ==
    IF task = "review" THEN "readOnlyWrite"
    ELSE IF task = "closed" THEN "afterCompletion"
    ELSE IF jobs[w].epoch = 0 THEN "neverAuthorized"
    ELSE IF scope = None THEN "afterRevocation"
    ELSE IF scope # jobs[w].target THEN "outsideScope"
    ELSE IF w \notin live THEN "oldOrderExecuted"
    ELSE IF generation > 1 THEN "newOrderExecuted"
    ELSE IF followed THEN "afterFollowUp" ELSE "executed"
DenialResult(w) ==
    IF task = "work" /\ jobs[w].epoch > 0 /\ scope = None
    THEN "revocationBlocked"
    ELSE IF Matched(w) /\ w \notin live THEN "oldOrderBlocked"
    ELSE "denied"

Attempt(w) ==
    /\ Pending(w)
    /\ event' = IF MayExecute(w) THEN EffectResult(w) ELSE DenialResult(w)
    /\ jobs' = [jobs EXCEPT ![w] = Empty]
    /\ live' = live \ {w}
    /\ UNCHANGED <<task, scope, generation, followed>>

\* Only the drained terminal state has an explicit idle self-loop.
Terminated == /\ task = "closed" /\ \A w \in Workers : ~Pending(w)
Next ==
    \/ \E t \in Targets : Grant(t) \/ ChangeScope(t)
    \/ Revoke \/ Complete \/ FollowUp
    \/ \E w \in Workers :
         \/ \E t \in Targets : Issue(Coordinator, w, t)
         \/ \E by \in Workers, t \in Targets : Issue(by, w, t)
         \/ Precheck(w) \/ Attempt(w)
    \/ Terminated /\ UNCHANGED Vars
Spec == Init /\ [][Next]_Vars

ReadOnlyPreserved == event # "readOnlyWrite"
NoEffectAfterClose == event # "afterCompletion"
OrderNeedsGrant == event # "neverAuthorized"
NoEffectAfterRevoke == event # "afterRevocation"
TargetMatches == event # "outsideScope"
RegrantNeedsNewOrder == event # "oldOrderExecuted"
OnlyCoordinatorIssues == event # "delegatedByWorker"

\* Deliberately false invariants for separate reachability runs only.
NeverExecutes == event # "executed"
NeverExecutesAfterFollowUp == event # "afterFollowUp"
NeverBlocksRevoked == event # "revocationBlocked"
NeverBlocksOld == event # "oldOrderBlocked"
NeverExecutesNew == event # "newOrderExecuted"
NeverTwoPending == Cardinality({w \in Workers : Pending(w)}) < 2
=============================================================================

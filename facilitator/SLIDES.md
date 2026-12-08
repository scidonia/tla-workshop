# Vericoding: Getting It Right!

Slide text and speaker notes. The editable deck is `facilitator/vericoding-slides.pptx`.


## 1. Vericoding: Getting It Right!

**Timing:** 00–02

Finding a Python concurrency bug with TLA+

Two-hour workshop + 45-minute discussion

**Speaker notes:** Welcome. This session assumes Python familiarity but no TLA+ background. Tools should already be installed. We will connect one implementation bug to a model counterexample and then a repair.

## 2. One ticket. Two clients.

**Timing:** 02–05

A community workshop has one place left.

Two clients request that place.

What outcomes should the server permit?

**Speaker notes:** Ask the audience before showing code. Either client may win. Two successes violate the business requirement. The audit is diagnostic, not payment. Keep the scenario concrete.

## 3. The service contract

**Timing:** 05–08

*Assuming the service, clients and audit continue to make progress.

Property | Requirement
--- | ---
No overselling | Bookings never exceed capacity
Nonnegative stock | Remaining tickets never become negative
Accounting | Remaining + bookings = capacity
Honest replies | An ok reply corresponds to a booking
Justified rejection | A full reply means no tickets remain
One outcome | At most one reply and one ticket per client
Progress* | Every request eventually gets a reply*

**Speaker notes:** This lists S1-S6 and P1. The formal Spec and invariants follow on slides 15 and 16. Distinguish safety from eventual response. Do not promise completion without environmental assumptions.

## 4. Today’s investigation

**Timing:** 08–10

Minutes | Activity
--- | ---
00–40 | Predict, run and explain two Python schedules
40–60 | Inventory, one TLA+ action and a break
60–95 | Extract, review and trace the model
95–120 | Repair, retest and qualify the result
120–165 | Questions and extensions

**Speaker notes:** Give pairs the pack. The first two hours include exercises and a five-minute break. There is a separate 45-minute discussion. The reference model is available if an LLM or installation fails.

## 5. A server inside one process

**Timing:** 10–13

Component | Role
--- | ---
Clients | Send one request each
Request queue | Reliable, unbounded FIFO
Dispatcher | Start a handler for each request
Handlers | Share inventory and await audit
Reply queues | One mailbox per client

**Speaker notes:** This is runnable message-passing architecture, not a socket simulation. The deliberately small transport lets us see channels and guards. No crashes, retries, threads or cancellation. Source: https://docs.python.org/3/library/asyncio-queue.html

## 6. The reservation handler

**Timing:** 13–16

```text
eligible = inventory.remaining > 0
if eligible:
    await audit.record_attempt(client)
    inventory.remaining -= 1
    inventory.booked.add(client)
    outcome = "ok"
else:
    outcome = "full"
replies[client].put_nowait(outcome)
```

**Speaker notes:** Read the handler aloud with the code visible. Before running either schedule, ask pairs to write down the replies and final stock they expect for each. Let them finish before advancing.

## 7. Exercise 1: run both schedules

**Timing:** 16–31

Write down both predictions before running either command.
Record both checks and both commits in the forced run.
Explain why the sequential run misses this interleaving.

```text
python3 code/starter.py --schedule sequential
python3 code/starter.py --schedule forced
```

**Speaker notes:** Give pairs the full fifteen minutes with Exercise 1. Ask them to identify the await in their four-row trace and test the requirements against the final stock and bookings. Collect a prediction and a trace before projecting either result.

## 8. The sequential test passes

**Timing:** 31–33

```text
python3 code/starter.py --schedule sequential

check c1: remaining=1, eligible=True
commit c1: remaining=0
check c2: remaining=0, eligible=False

replies=["ok", "full"]
SAFE
```

**Speaker notes:** Compare the sequential output with the predictions. Ask which orderings this run exercises. The slide abbreviates the full trace.

## 9. Where another task can run

**Timing:** 33–35

The availability check reads shared stock.

The audit call can suspend this handler.

Another handler can change stock before this one resumes.

**Speaker notes:** Use the exact audit stub in the source. asyncio.sleep(0) deliberately yields. Not every await must suspend, but this one can. Synchronous check/update spans do not yield to another task in the stated environment. Source: https://docs.python.org/3/library/asyncio-task.html

## 10. Both clients saw one ticket

**Timing:** 35–38

The successful check becomes stale while the handler awaits audit.

Operation | Remaining | Bookings
--- | --- | ---
Client A checks | 1 | 0
Client B checks | 1 | 0
Client A commits | 0 | 1
Client B commits | −1 | 2

**Speaker notes:** Client names are illustrative; the supplied forced Python run normally releases the second arriver first. The winner is not specified. This is a check-then-act race, not a lost-update example.

## 11. Accounting can still look right

**Timing:** 38–40

Conservation alone does not forbid overselling.

```text
remaining + number_of_bookings == capacity

       -1 + 2 == 1
```

**Speaker notes:** Ask whether the accounting invariant catches the failure. It does not. Both NoOversell and StockNonnegative express constraints that accounting alone misses. This motivates deriving properties from the actual requirement.

## 12. Exercise 2: inventory the Python

**Timing:** 40–45

Start from your four-row trace and the Python source.
List state and channels. Mark possible scheduling sites.
Group uninterrupted code into atomic spans.
Give each critical window a witness and cite the row IDs.

**Speaker notes:** Use STAGE1_INVENTORY_PROMPT.md with SPEC.md and code/starter.py. Pairs can build the four tables by hand or with an LLM. Have them point from their trace to a source span and carry the completed inventory into Stage 2 after the break.

## 13. Notation for this workshop

**Timing:** 45–46

Notation | Read it as
--- | ---
x' | x in the next state
/\   \/   ~ | and   /   or   /   not
UNCHANGED x | x keeps its current value
[c \in Clients |-> value] | A function indexed by client
[f EXCEPT ![c] = v] | f with c mapped to v
\E c \in S : P   /   \A c \in S : P | some / every c in S satisfies P
IF P THEN a ELSE b | conditional expression
Cardinality(S) | number of elements in S
Append(q, c), Head(q), Tail(q) | FIFO sequence operations

**Speaker notes:** Read the table left to right. `!` in `EXCEPT` marks the update path, not negation; negation is `~`. `EXCEPT` builds a new function and does not mutate. `\E` is "there exists"; `\A` is "for all". `IF ... THEN ... ELSE ...` is an expression. `Cardinality(S)` counts a finite set. `<<a, b>>` is a tuple, used by `UNCHANGED <<x, y>>`. `[Next]_vars` means a `Next` step or a stutter step. `LET x == e IN P` introduces a local definition. `#` means not equal; `\cup` is set union; `\subseteq` is subset. A guard is a conjunct that must hold for the action to be enabled; a disabled action is not an error. Source: https://learntla.com/

## 14. Concurrency as a state transition system

**Timing:** 46–50

**Visual:** `facilitator/images/state-diamond.svg` (state graph) and `facilitator/images/interleaving-lattice.svg` (six paths); the deck embeds the PNG renders.

A state is an assignment; a transition is one task's step; a schedule is a path.

Each step: guard `x > 0`; `x' = x - 1`. Both paths finish at `x = 0`.

Two tasks, two steps each: six paths; three tasks: 90; five: 113,400.

**Speaker notes:** A state assigns values to shared and local variables. A transition is one task's next step. Every A or B step here is enabled only when x > 0 and updates x' = x - 1, so it reads the previous x. Starting at x = 2, each task decrements once; both paths finish at x = 0, but the intermediate state records who went first. The lattice is a separate scheduling example: two tasks with two steps each have six orders; three tasks give 90; five give 113,400; n tasks with k steps each give (nk)!/(k!)^n. This is why we do not enumerate interleavings by hand, and why TLC explores reachable states. Avoid teaching all of temporal logic here: actions are predicates, and TLC checks the finite configured model. Turn to Send for a worked action. Source: https://github.com/tlaplus/tlaplus/blob/master/USE.md

## 15. Exercise 2: draft the model

**Timing:** 60–68

Use the spec, starter and completed inventory.

Map Python spans to actions using the inventory IDs.

Restate S1–S6, then draft Extracted.tla and Extracted.cfg.

Record two assumptions in the workbook.

**Speaker notes:** Use STAGE2_EXTRACTION_PROMPT.md in a fresh chat with those three inputs, or draft by hand. Preserve the observed implementation. Ask pairs to explain what their model remembers across suspension and to justify each action boundary.

## 16. The model review

**Timing:** 68–75

Check | Failure to reject
--- | ---
Atomicity | Check and commit merged
Guard fidelity | Fresh stock check invented
Channels | FIFO silently becomes an unordered set
Next-state values | Variables left unconstrained
Requirements | NoOversell inserted as an action guard

**Speaker notes:** Have pairs exchange drafts. A green result for the wrong model is not useful. Correct parser errors without casually changing semantics. The rubric has ten rows and explicit critical checks. Mark each critical-window ID in the review. Collect one disputed guard or boundary before opening the reference at minute 75.

## 17. The reference action map

**Timing:** 75–76

Code | TLA+ action
--- | ---
Client sends request | Send(c)
Server creates handler | Dispatch
Check, then enter audit await | Check(c)
Resume, reserve, publish reply | Commit(c)
Client consumes reply | Receive(c)

**Speaker notes:** Supply the reference now so all pairs can progress. Explain the abstraction of dispatcher scheduling and audit completion. It is not a mechanically verified translation. The test gate is not part of the reference service model.

## 18. The crucial action boundary

**Timing:** 80–81

Check reads availability and enters the audit phase.

Commit resumes after audit and allocates the ticket.

The model must preserve the state between them.

**Speaker notes:** An atomic reserve model would encode a stronger implementation. Check and Commit must be separate because another handler can act during audit. Commit includes reply publication because there is no further await before put_nowait.

## 19. Walkthrough: run TLC

**Timing:** 81–85

Place your four-row Python trace beside the TLC log.
Find the first bad state and trace back to both checks.

```text
python3 tools/run_tlc.py buggy

Error: Invariant NoOversell is violated.
```

**Speaker notes:** Actual result from evidence/tlc-buggy.txt. The runner regards this failure as expected. Show the raw log so learners see control state, channels and bookings rather than only the error line. This is a facilitator walkthrough, not a separate workbook exercise.

## 20. The checker finds the stale decisions

**Timing:** 85–90

Both ok replies exist before either client consumes them.

State | Worker A | Worker B | Stock
--- | --- | --- | ---
After both checks | audit | audit | 1
After first commit | done | audit | 0
After second commit | done | done | −1

**Speaker notes:** These rows summarise states 7, 8 and 9 in the recorded TLC trace. The bad state has booked={c1,c2}. Exact client names and search order may vary. A violation at commit is sufficient; we need not wait for reply consumption. Ask pairs which two Python events have occurred by state 7 and which two are still to come.

## 21. Model counterexample, code witness

**Timing:** 90–95

The model permits both checks before either commit.

The forced audit schedule reproduces that pattern.

Review extra model schedules before accepting other findings.

**Speaker notes:** The abstract scheduler permits more orders than the concrete Python ready queue in some places. We demonstrate this relevant failure in code. This is not a proof of exact trace correspondence, and not every future model counterexample is automatically a real implementation bug.

## 22. Exercise 3: patch and run

**Timing:** 95–105

Keep the audit. Prevent overselling and reply to both clients.

Run your edited starter with --schedule forced.

Mark the corresponding change in the model.

**Speaker notes:** Give pairs ten minutes before showing the reference patch. Ask them to keep the async audit and the full reply on rejection, record the replies and stock from their own run, and identify the guard or update that changes in their model.

## 23. The repaired commit

**Timing:** 105–107

```text
await audit.record_attempt(client)
if inventory.remaining > 0:
    inventory.remaining -= 1
    inventory.booked.add(client)
    outcome = "ok"
else:
    outcome = "full"
replies[client].put_nowait(outcome)
```

**Speaker notes:** Excerpt of the post-audit repair. The initial availability check remains in the complete program. This is atomic only relative to other tasks on the one event loop with no await in the check/update span. A multi-process database deployment requires a different argument.

## 24. Repair comparison: one model change

**Timing:** 107–108

Fixed = FALSE preserves the bug.
Fixed = TRUE checks stock at commit.

```text
Commit(c) ==
    /\ workerPC[c] = "audit"
    /\ IF ~Fixed \/ remaining > 0
          THEN ... reserve and publish ok ...
          ELSE ... preserve stock, publish full ...
```

**Speaker notes:** This is the repair comparison, not the extracted model. It adds a post-audit guard through the reference model's Fixed switch; the extracted Commit on slide 19 has no such switch. This is an abbreviated excerpt, not a runnable replacement. Open the complete action in Reservation.tla. Inspect the unchanged variables and reply branch. Do not just change the config and assume the code matches. Syntax: ~ is not; \/ is or; IF ... THEN ... ELSE ... is an expression; ... marks elided actions.

## 25. The same schedule after repair

**Timing:** 108–110

One ok reply. One full reply. Stock zero.

```text
python3 code/reservation.py --mode fixed
python3 tools/run_tlc.py fixed
python3 tools/run_tlc.py fixed-3clients
python3 -m unittest discover -s code -v
```

**Speaker notes:** The default schedule is forced, clients=2, capacity=1. Also run each learner’s edited starter: the provided regression tests exercise the reference file, not their patch. Either client may win.

## 26. What we checked

**Timing:** 110–113

Configuration | Observed result
--- | ---
Buggy: 2 clients, capacity 1 | NoOversell violation
Fixed: 2 clients, capacity 1 | 41 distinct reachable states, no error
Fixed: 3 clients, capacity 2 | 252 distinct reachable states, no error
Fixed + fairness: 2 clients | AllReplied checked, no error

**Speaker notes:** Actual preparation runs, TLC tools release v1.7.4, TLC 2.19. See evidence logs. Counts describe these exact configurations and model, not a universal proof. The buggy search stopped at its first violation.

## 27. The remaining obligations

**Timing:** 113–115

Review the code-to-model correspondence.

Revisit the model when the environment changes.

Finite instances do not establish arbitrary client counts.

A specification still needs to express the intended service.

**Speaker notes:** Ask participants to name excluded features: retries, crashes, audit failures, cancellation, processes, database isolation, network loss. A useful method can have an explicit scope without claiming end-to-end verification.

## 28. Exit exercise

**Timing:** 115–120

Why would atomic Reserve hide this bug?

What changes with two server processes?

What does our passing TLC run establish?

**Speaker notes:** Collect responses before giving the answers. Good answers identify the intermediate stale-check state, loss of the one-event-loop assumption, and a finite model result rather than a Python correctness theorem.

## 29. Questions and discussion

**Timing:** 120–165

The trace and TLA+ notation

Model fidelity and LLM extraction

Applying the method to your systems

**Speaker notes:** 45-minute discussion. Suggested split: 15 minutes trace/syntax, 15 minutes model fidelity, 15 minutes applications. The next slides are optional supporting material, not additional required teaching time.

## 30. Optional: safety and progress

**Timing:** Q&A

Eventual response assumes audit completion and scheduling.

```text
Spec == Init /\ [][Next]_vars

AllReplied == <>Done

FairSpec adds weak fairness to
dispatch and each per-client action.
```

**Speaker notes:** Run python3 tools/run_tlc.py live if relevant. Weak fairness of Commit represents the audit eventually completing when a handler awaits it. Remove fairness to expose indefinite stuttering. Safety required no such assumption. Syntax: `[][Next]_vars` means every step satisfies Next or stutters; `<>Done` means Done eventually; `WF_vars(A)` is weak fairness for action A. Source: https://learntla.com/

## 31. Optional: the lock alternative

**Timing:** Q&A

A lock around only the write leaves the check stale.

A lock around check and audit serializes the whole operation.

The all-clients audit gate then needs a different test design.

**Speaker notes:** Source: https://docs.python.org/3/library/asyncio-sync.html. A lock can be a valid repair but the forced test barrier will deadlock if the first handler holds the lock while waiting for all others. Distinguish the production protocol from test instrumentation. A local asyncio lock cannot coordinate separate processes.

## 32. Optional: the next tutorial

**Timing:** Q&A

Retries require request identities and deduplication.

Crashes require recovery and durable state.

A database requires transaction semantics.

Each change adds concrete modelling obligations.

**Speaker notes:** Use participant examples. Avoid promising automatic translation. The reusable workflow is to name the requirement, expose shared state and boundaries, draft a model, review correspondence, inspect a trace, reproduce it and validate a repair. References are in SOURCES.md.

## 33. The model’s state

**Timing:** Reference

Variable | Meaning
--- | ---
remaining, booked | Shared stock and successful client IDs
requests | FIFO sequence of client IDs
clientPC, workerPC | Per-client control phases
reply, result | Pending reply and consumed outcome

**Speaker notes:** A set of booked IDs supports reply identity checks. One reply slot per client is sufficient only because the exercise allows one request per client. workerPC=audit remembers a successful check without an extra eligible variable.

## 34. Init
**Timing:** Reference
```tla
Init ==
/\ remaining = Capacity
/\ booked = {}
/\ requests = <<>>
/\ clientPC = [c \in Clients |-> "ready"]
/\ workerPC = [c \in Clients |-> "idle"]
/\ reply = [c \in Clients |-> "empty"]
/\ result = [c \in Clients |-> "none"]
```
**Speaker notes:** One initial state: full stock, no bookings, empty request sequence, all clients ready, all handlers idle, every mailbox empty and every result empty. No transition has run yet.
## 35. One complete action

**Timing:** Reference

```text
Send(c) ==
    /\ clientPC[c] = "ready"
    /\ requests' = Append(requests, c)
    /\ clientPC' =
           [clientPC EXCEPT ![c] = "waiting"]
    /\ UNCHANGED <<remaining, booked,
                   workerPC, reply, result>>
```

**Speaker notes:** Read each conjunct. The first is a guard. Two variables change and all others are constrained to stay equal. TLA+ does not implicitly preserve variables omitted from an action. Syntax: [f EXCEPT ![c] = v] evaluates to a new function; <<a, b>> is a tuple; UNCHANGED <<x, y>> says both variables keep their values. /\ is conjunction. Ask pairs to find the corresponding send span in their inventory. The notation table is on slide 13 for lookup. Break at 55 and resume at 60.

## 36. Dispatch

**Timing:** Reference

```tla
Dispatch ==
/\ Len(requests) > 0
/\ LET c == Head(requests) IN
/\ workerPC[c] = "idle"
/\ workerPC' = [workerPC EXCEPT ![c] = "check"]
/\ requests' = Tail(requests)
/\ UNCHANGED <<remaining, booked,
               clientPC, reply, result>>
```

**Speaker notes:** Dispatch removes the FIFO head and starts that handler. It does not touch stock. Point back to Send: one request per client follows from clientPC.

## 37. Check

**Timing:** Reference

```tla
Check(c) ==
/\ workerPC[c] = "check"
/\ IF remaining > 0
   THEN /\ workerPC' = [workerPC EXCEPT ![c] = "audit"]
        /\ UNCHANGED reply
   ELSE /\ workerPC' = [workerPC EXCEPT ![c] = "done"]
        /\ reply' = [reply EXCEPT ![c] = "full"]
/\ UNCHANGED <<remaining, booked,
               requests, clientPC, result>>
```

**Speaker notes:** Check reads stock and either enters audit or rejects immediately. It does not commit. The audit phase is the remembered successful check; this is the boundary the bug depends on.

## 38. Commit

**Timing:** Reference

```tla
Commit(c) ==
/\ workerPC[c] = "audit"
/\ remaining' = remaining - 1
/\ booked' = booked \cup {c}
/\ reply' = [reply EXCEPT ![c] = "ok"]
/\ workerPC' = [workerPC EXCEPT ![c] = "done"]
/\ UNCHANGED <<requests, clientPC, result>>
```

**Speaker notes:** This is the commit extracted from `starter.py`: audit resumes, stock decreases, the client is booked, and `ok` is published. There is no post-audit stock guard. The `Fixed` comparison belongs only to the repair slide; it is not part of the extracted model.

## 39. Receive

**Timing:** Reference

```tla
Receive(c) ==
/\ clientPC[c] = "waiting"
/\ reply[c] # "empty"
/\ result' = [result EXCEPT ![c] = reply[c]]
/\ reply' = [reply EXCEPT ![c] = "empty"]
/\ clientPC' = [clientPC EXCEPT ![c] = "done"]
/\ UNCHANGED <<remaining, booked,
               requests, workerPC>>
```

**Speaker notes:** Receive consumes the mailbox and records the observed result. It does not touch stock. The result variable keeps the reply visible after the mailbox is cleared.
## 40. Next and Spec

**Timing:** Reference

```tla
Done == \A c \in Clients : clientPC[c] = "done"
Finish == Done /\ UNCHANGED vars
Next == Dispatch \/
        (\E c \in Clients : Send(c) \/ Check(c) \/
         Commit(c) \/ Receive(c)) \/ Finish
Spec == Init /\ [][Next]_vars
```

**Speaker notes:** Next is the union of dispatch, one client or handler action, and finish. Spec is Init plus every step being Next or a stutter. There is no fairness here; progress is a separate optional property.

## 41. Invariants

**Timing:** Reference

```tla
TypeOK ==
/\ remaining \in (-Cardinality(Clients))..Capacity
/\ booked \subseteq Clients
/\ requests \in Seq(Clients)
/\ Len(requests) <= Cardinality(Clients)
/\ clientPC \in [Clients -> {"ready", "waiting", "done"}]
/\ workerPC \in [Clients -> {"idle", "check", "audit", "done"}]
/\ reply \in [Clients -> {"empty", "ok", "full"}]
/\ result \in [Clients -> {"none", "ok", "full"}]

NoOversell == Cardinality(booked) <= Capacity
StockNonnegative == remaining >= 0
Accounting == remaining + Cardinality(booked) = Capacity
ReplySound == \A c \in Clients :
  (reply[c] = "ok" \/ result[c] = "ok") => c \in booked
FullWhenExhausted == \A c \in Clients :
  (reply[c] = "full" \/ result[c] = "full") => remaining <= 0
```

**Speaker notes:** TypeOK is the representation domain, not a safety requirement. The five requirements are NoOversell, StockNonnegative, Accounting, ReplySound, and FullWhenExhausted. In the bad state, Accounting still holds: -1 + 2 = 1.

## 42. The race window
**Timing:** 31-40

```mermaid
sequenceDiagram
    participant H1 as Handler c1
    participant H2 as Handler c2
    participant I as Inventory
    H1->>I: check remaining=1; eligible=True
    H2->>I: check remaining=1; eligible=True
    Note over H1,H2: both handlers suspend at the audit await
    H1->>I: commit: remaining=0; booked={c1}
    H2->>I: commit: remaining=-1; booked={c1,c2}
    Note over I: both replies are ok; capacity is 1
```

**Speaker notes:** The sequence is the guide race diagram. H1 and H2 both read remaining=1 and remember eligibility. Both suspend at the audit await. H1 commits first, remaining 1->0. H2 resumes with the stale decision, commits, remaining 0->-1, and both replies are ok.

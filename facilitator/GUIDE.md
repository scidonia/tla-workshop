# Facilitator guide and answer key

## Before the room arrives

Run every command in SETUP.md. Keep the terminal font readable. Open starter.py, SPEC.md and Reservation.tla. Keep the reference fixed implementation closed until Exercise 3 (the repair exercise). Save a clean copy before learners edit. The two hours assumes pre-installed tools, not a live install party.

## 00–10: start with the obligation

Say: “We have one ticket and two clients. Which outcomes should the service allow?” Accept either winner, reject two successes. Ask for both a safety statement and a progress statement. Explain the single-process scope early so nobody assumes the queues model a failure-prone network.

## 10–31: predict and run both Python schedules

Show the server and handler on slides 5–6. Ask pairs to predict replies and final stock for both schedules while the handler is still visible. On slide 7, leave the two commands on screen for fifteen minutes. Each pair records the two checks and two commits, identifies the await and explains why its sequential run misses this interleaving.

## 31–40: debrief Exercise 1

Ask for a pair's trace before showing slides 8–11. The forced audit gate selects a possible completion schedule. Both handlers read stock 1, remember eligibility and decrement. NoOversell and StockNonnegative fail. Accounting holds, as does ReplySound because both successful replies correspond to bookings. Keep the four-row trace on the worksheet. The same sequence is slide 10.

The race window:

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

## 40–55: inventory, notation and the model appendix

Start Exercise 2 on slide 12. Give pairs five minutes with STAGE1_INVENTORY_PROMPT.md, SPEC.md and starter.py. Trace the check events to their source and fill the four inventory tables. Use the notation on slide 13 and the state graph on slide 14. The complete model is appendix 33–41, shown at minute 75. Ask pairs to locate Send in their inventory; Send is slide 35. Slide 13 is the notation lookup. Break at 55.

## 60–80: draft, review, then release the reference

Resume Exercise 2 on slide 15. Use STAGE2_EXTRACTION_PROMPT.md with the spec, starter and completed inventory, or build the model manually. Pairs have eight minutes to draft and map their actions to inventory IDs. The Stage 2 response restates S1–S6 before the files. Spend seven minutes on peer review (slide 16). Ask what happens if two handlers pass the availability check, and which assumption permits each action to run atomically.

At minute 75, supply the reference and show the action map on slide 17. Walk the complete model appendix 33–41 in order: state, Init, Send, Dispatch, Check, Commit, Receive, Next/Spec, invariants. Compare one boundary where a draft and the reference differ.

## 80–95: TLC walkthrough

Use slides 18–21. Run the buggy configuration, locate the first violating state and work back to the two successful checks. Have pairs put their Exercise 1 trace beside TLC states 7–9. Ask which events have happened at state 7, while stock is still 1. The witness should agree on these events even if the client order differs.

## 95–110: Exercise 3 and repair comparison

Keep slide 22 on screen for ten minutes. Pairs patch their own starter, retain the asynchronous audit and rejection reply, and run their patch under the forced schedule. Ask them to mark the matching change in the model. At minute 105, show the repaired Python and model guard (slides 23–24). Use slide 25 for the reference run and fixed TLC checks. Compare the number of successes and remaining stock with the pairs' results. Either client may win.

If a pair proposes a lock, ask what happens to the stale eligibility decision with a write-only lock. A lock held across audit can block the forced test gate waiting for a second arrival. The lock alternative is on slide 31 for discussion.

## 110–120: limits and transfer

Ask what a green finite TLC result means. Accept the wording in MODEL_REVIEW.md. The tutorial does not prove that an LLM extracts correct semantics, prove arbitrary-size correctness, establish database behaviour, or handle network failures. It does produce a model-level bug with a concrete implementation witness and a checked repair under stated assumptions.

## 120–165: question session

Use 120–135 for questions about the trace and syntax, 135–150 for model fidelity and AI-assisted extraction, and 150–165 for applying the method to participants' systems. These are prompts, not mandatory lectures. Slides 32–34 cover optional topics. Slides 35–40 are lookup material.

### Likely questions

**Can async code have races on one thread?** Yes. A decision can depend on state that changes while the task is suspended. This is a logical race rather than simultaneous unsynchronised CPU memory access.

**Is every await a context switch?** No. An awaited operation can complete immediately. Our audit stub deliberately suspends. A general model must consider whether suspension is possible and may allow both immediate and delayed completion.

**Why not just add a unit test?** The forced test is valuable and remains in the pack. Model checking searches the abstract schedules without our having to guess a single interleaving. Tests also help determine whether a model counterexample corresponds to the implementation.

**Can the LLM be trusted to translate?** Treat its output as a candidate. Use source mapping, invariant separation, mutation challenges and executable witnesses. This pack contains a human-authored reference and reusable prompt, not an evaluated extraction benchmark.

**Does TLC prove it for any number of users?** No. These configurations are finite instances. A parameterised proof needs additional reasoning or a proof system.

**Does correct accounting prove correct allocation?** No. Negative stock still satisfies the accounting equation. Use properties that express the actual business prohibition.

**Is the model's scheduler exactly Python's?** No. It abstracts scheduling and audit completion. It allows broader interleavings in some places. The selected failing schedule is concretely reproduced. A general preservation theorem is outside scope.

**Why not include a lock in the reference model?** The chosen fix has no suspension in its check/update region. If the repaired region must await, introduce lock ownership and acquire/release guards explicitly.

**What if the audit fails?** The exercise assumes successful completion. If exceptions are introduced, model handler failure, replies and any compensation. This audit is diagnostic; do not re-label it a payment service without changing the requirements.

**What happens with retries?** Client identity no longer uniquely identifies one attempt. Add request IDs, in-flight and completed records, and duplicate semantics. Exactly-once processing is a different exercise.

**What if we add a database?** Reassess atomicity at the database boundary. A read followed by a write can race across processes even if each process has a local lock. Model the transaction or conditional update actually used.

## Answer key for exit exercise

1. Atomic Reserve removes the intermediate state where both workers have passed their guards; it represents a stronger implementation.
2. One event loop controlling all inventory updates is no longer true. Shared database semantics matter.
3. Name the concrete configuration, reachable finite states, checked properties, and missing general correspondence/parameterised proof.

## Recovery plan

Python error: switch to the reference file, preserve the learner's patch for later. TLC parser error: compare action-by-action against the reference, watching primed variables and backslashes. Java unavailable: use the actual saved log and ask the pair to reconstruct the trace. LLM unavailable: complete the state/action table manually. Running late: skip live.cfg and use the supplied fixed model, but retain the code/model mapping discussion.

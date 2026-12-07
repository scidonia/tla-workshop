# Facilitator notecards

Short cues only. Open the linked file/slide at the marked point. Participant
code and exercises are on `main`; the reference model and facilitator answer
material are on `reference`. Do not project the `reference` links before the
answer point.

## Link key

**Participant branch (`main`)**

- [Specification](https://github.com/scidonia/tla-workshop/blob/main/SPEC.md)
- [Starter: check/await/commit](https://github.com/scidonia/tla-workshop/blob/main/code/starter.py#L40-L55)
- [Starter: audit gate](https://github.com/scidonia/tla-workshop/blob/main/code/starter.py#L29-L37)
- [Starter: server/client](https://github.com/scidonia/tla-workshop/blob/main/code/starter.py#L58-L73)
- [Starter: run schedules](https://github.com/scidonia/tla-workshop/blob/main/code/starter.py#L76-L106)
- [Fixed handler](https://github.com/scidonia/tla-workshop/blob/main/code/reservation.py#L40-L60)
- [Tests](https://github.com/scidonia/tla-workshop/blob/main/code/test_reservation.py)
- [Workbook](https://github.com/scidonia/tla-workshop/blob/main/exercises/WORKBOOK.md)
- [Stage 1 inventory prompt](https://github.com/scidonia/tla-workshop/blob/main/exercises/INVENTORY_PROMPT.md)
- [Stage 2 extraction prompt](https://github.com/scidonia/tla-workshop/blob/main/exercises/LLM_PROMPT.md)
- [Model review rubric](https://github.com/scidonia/tla-workshop/blob/main/exercises/MODEL_REVIEW.md)

**Reference branch**

- [Reference model](https://github.com/scidonia/tla-workshop/blob/reference/models/Reservation.tla)
- [Send / Check / Commit](https://github.com/scidonia/tla-workshop/blob/reference/models/Reservation.tla#L18-L54)
- [Invariants](https://github.com/scidonia/tla-workshop/blob/reference/models/Reservation.tla#L80-L86)
- [Buggy config](https://github.com/scidonia/tla-workshop/blob/reference/models/buggy.cfg)
- [Fixed config](https://github.com/scidonia/tla-workshop/blob/reference/models/fixed.cfg)
- [TLC runner](https://github.com/scidonia/tla-workshop/blob/reference/tools/run_tlc.py)
- [TLC buggy log](https://github.com/scidonia/tla-workshop/blob/reference/evidence/tlc-buggy.txt)
- [Results](https://github.com/scidonia/tla-workshop/blob/reference/evidence/RESULTS.md)
- [Mapping](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/MAPPING.md)
- [Trace](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/TRACE.md)
- [Guide](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/GUIDE.md)
- [Slides source](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/SLIDES.md)
- [State diamond](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/images/state-diamond.svg)
- [Interleaving lattice](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/images/interleaving-lattice.svg)
- [Deck](https://github.com/scidonia/tla-workshop/blob/reference/facilitator/vericoding-slides.pptx)

## Card 0 — Before the room

- Open deck at slide 1.
- Tabs: participant Python shell; facilitator/reference shell; editor.
- Run setup preflight. Keep `evidence/` ready if live TLC fails.
- Open: Spec; Starter check/await/commit; Workbook Exercise 1.
- Check: `python3 code/starter.py --schedule sequential`; `forced`.
- Close: reference model, fixed handler, mapping, trace.

## Card 1 — 00–10, slides 1–4

- Say: one ticket, two clients; one request each; audit can suspend.
- Say: separate safety (“never”) from progress (“eventually”).
- Ask: which outcomes should be allowed? What must never happen?
- Open: Spec safety S1–S6.
- Do not reveal the await boundary or repair yet.
- Watch: “two successes” is the business failure; winner is unspecified.

## Card 2 — 10–25, slides 5–8

- Say: clients → request queue → dispatcher → handler → reply mailbox.
- Say: synchronous code between awaits is atomic on one event loop.
- Open: Starter server/client; Starter check/await/commit; audit gate.
- Run: `python3 code/starter.py --schedule sequential`.
- Ask: which objects are shared? which values are local? where can another task run?
- Point: `eligible` is local; `trace` is diagnostic; the GIL is irrelevant.
- Watch: do not call `await` the bug; it is the boundary that exposes it.

## Card 3 — 25–40, slides 9–11

- Say: the forced gate is test instrumentation, not product behaviour.
- Open: Workbook Exercise 1; Starter audit gate.
- Run: `python3 code/starter.py --schedule forced`.
- Ask: which requirement fails? Does accounting fail? (No: `-1 + 2 = 1`.)
- Point: two successful checks, two commits; stock `-1`; replies both `ok`.
- Watch: winner order varies; the gate does not invent shared state.

## Card 4 — 40–55, slides 12–22

- Say: a state is an assignment; a transition is one task’s step; a schedule is a path.
- Say: two tasks with two steps each give six paths; three give 90; five give 113,400.
- Say: Check and Commit are separate actions because an await separates them.
- Open: slide 12 state diamond and lattice; slide 13 notation; slides 16–21 model actions;
  [Send / Check / Commit](https://github.com/scidonia/tla-workshop/blob/reference/models/Reservation.tla#L18-L54).
- Point: slide 15 Send; 16 Dispatch; 17 Check; 18 Commit; 19 Receive; 20 Next/Spec; 21 invariants.
- Ask: what differs between the two paths? why is `x = 1` with “A done” not the same state as “B done”?
- Watch: `EXCEPT`, `UNCHANGED`, `/\`, guards; do not teach all temporal logic.

## Card 5 — 55–60, break (no slide)

- Say: resume at 60; next is inventory and extraction.
- Open: Stage 1 inventory prompt; Stage 2 extraction prompt; Model review.
- Help anyone whose setup failed; keep the reference model closed.

## Card 6 — 60–80, slides 23–26

- Say: Stage 1 inventory first; then Stage 2 model. Attach only Spec, starter, inventory.
- Open: Workbook Exercise 2; Inventory prompt; Stage 2 prompt; Model review.
- Ask: which action maps to which code span? what decision crosses the await?
- Watch: atomic Reserve; invented fresh check; `NoOversell` as a guard; merged Check/Commit.
- At minute 75: open Mapping and reference model; all pairs continue from reference.
- Say: the Stage 2 response must restate S1–S6 before the TLA+ files.

## Card 7 — 80–95, slides 27–29

- Say: walk through the TLC result; this is a facilitator demo, not a separate workbook exercise.
- Say: find first bad state; work backwards to both checks.
- Open: Buggy config; TLC runner; TLC buggy log; Trace.
- Run: `python3 tools/run_tlc.py buggy` on `reference`.
- Ask: where did each handler check? where did it commit? why are both replies `ok`?
- Point: state 7 both in audit; state 8 first commit; state 9 second commit, stock `-1`.
- Watch: exact trace order may differ; the first violating state is enough.

## Card 8 — 95–110, slides 30–33

- Say: Exercise 3. Keep the audit; recheck stock after it returns; check and update without suspension.
- Open: Fixed handler; Commit in reference model; Guide repair section.
- Run: `python3 code/reservation.py --mode fixed --schedule forced`;
  `python3 -m unittest discover -s code -v`;
  `python3 tools/run_tlc.py fixed`; `fixed-3clients`.
- Ask: why is a lock around only the decrement insufficient? Why does a full lock deadlock with the all-clients gate? Does this fix multi-process?
- Point: no await between recheck and mutation; the winner is unspecified.
- Watch: do not claim a local lock fixes a database.

## Card 9 — 110–120, slides 34–36

- Say: this is a finite check of this model and configuration, not a proof.
- Open: Results; Model review honest wording; Spec scope.
- Ask the exit questions: atomic Reserve? two processes? what does TLC establish?
- Answer cues:
  - Atomic Reserve removes the suspension boundary; it models a stronger implementation.
  - Two processes break the one-event-loop assumption; use a database atomic update/transaction.
  - TLC explored these clients and this capacity; it did not prove arbitrary clients or code/model correspondence.
- Watch: no “proves the Python correct”.

## Card 10 — 120–165, slides 37–40

- Say: Q&A split: trace/notation, model fidelity, applying the method.
- Open: Guide Q&A; optional fairness config; lock alternative slide.
- Ask: retries? audit failure? database? network? arbitrary clients?
- Point: model additions bring new obligations; fairness is not a safety fix.
- Watch: time; use optional slides only when relevant.

## If something fails

- Python: switch to reference `reservation.py`; keep the learner patch.
- TLC parser: compare action-by-action with the reference; watch primed variables and `UNCHANGED`.
- Java missing: use the saved TLC log and reconstruct the trace.
- LLM unavailable: use the worksheet and reference skeleton.

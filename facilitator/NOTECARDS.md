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
- [Stage 1 inventory prompt](https://github.com/scidonia/tla-workshop/blob/main/exercises/STAGE1_INVENTORY_PROMPT.md)
- [Stage 2 extraction prompt](https://github.com/scidonia/tla-workshop/blob/main/exercises/STAGE2_EXTRACTION_PROMPT.md)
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

## Card 2 — 10–31, slides 5–7

- Trace the request and reply through the service. Show the handler.
- On slide 6, ask for replies and final stock for **both** schedules. Wait for pairs to write their predictions.
- Leave slide 7 up for fifteen minutes. Pairs run both commands, record four events and explain the sequential result.

## Card 3 — 31–40, slides 8–11

- Ask for one pair's trace, then show the sequential output and the await.
- Which two requirements fail? Which equation still holds at stock −1?
- Keep the trace open for the inventory and the TLC walkthrough. The race sequence is slide 42.

## Card 4 — 40–55, slides 12–17

- Start Exercise 2. Open the Stage 1 prompt, spec and starter. Allow five minutes for the four tables.
- Ask for the source span and scheduling site behind one row of the Python trace.
- Use the notation on slide 13 and the state diamond and lattice on slide 14. The complete model is appendix 33-41, shown after the draft. Read Send on slide 35 together. Find its guard, updates and unchanged variables.

## Card 5 — 55–60, break

- Resume with the Stage 1 inventories. Have the Stage 2 prompt and review rubric ready.

## Card 6 — 60–80, slides 18–22

- At 60, start the draft using the spec, starter and inventory. Map spans by ID and record two abstraction assumptions.
- At 68, exchange drafts. Can the two handlers in the Python trace take the same steps in this model?
- At 75, release the mapping and reference model. Show the map on slide 17 and walk appendix 33-41 in order. Ask how a successful check is remembered.

## Card 7 — 80–95, slides 23–26

- Run `python3 tools/run_tlc.py buggy` on `reference`. Open the buggy log and trace.
- Match the pairs' four Python events to TLC states 7–9. What has happened by state 7? Which commit first violates NoOversell?

## Card 8 — 95–110, slides 27–30

- Leave slide 22 up until minute 105. Pairs patch and run their own starter with `--schedule forced`. Ask them to mark the matching model change.
- At 105, show the fixed handler and model guard (slides 23-24). Check one success, one rejection and stock zero.
- Run the fixed configs and reference regression suite shown on slide 25. The suite exercises `reservation.py`; check the participants' own run separately.

## Card 9 — 110–120, slides 31–33

- Open Results and the scope in Spec. Ask what the finite check establishes.
- At 115, give pairs the exit questions. Collect answers before discussing the atomic Reserve, the one-event-loop assumption and the bounds of the checked configurations.

## Card 10 — 120–165, slides 34–37 and appendix

- Invite questions on the trace, model fidelity and applications. Open the fairness, lock or extension slide if the topic comes up.
- For lookup, slide 13 has the notation; appendix 33-41 is the complete model in order; slide 42 is the race sequence (state, Init, Send, Dispatch, Check, Commit, Receive, Next/Spec, invariants).

## If something fails

- Python: switch to reference `reservation.py`; keep the learner patch.
- TLC parser: compare action-by-action with the reference; watch primed variables and `UNCHANGED`.
- Java missing: use the saved TLC log and reconstruct the trace.
- LLM unavailable: use the worksheet and reference skeleton.

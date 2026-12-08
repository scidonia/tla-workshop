# Workshop outline

## Audience and prerequisites

Developers comfortable with functions, shared state and basic Python. Explain asyncio during the session; no temporal logic background required. Pair participants so every pair has a working Python 3.11+ and Java 11+ installation. Ask them to run setup at least one day before the workshop. A presenter-only demo is the fallback for installations that cannot run Java.

## Outcomes

Participants will be able to reproduce a check-then-act race, identify suspension points, translate code into guarded TLA+ actions and explicit channels, check an invariant with TLC, trace a counterexample back to code, repair the atomicity boundary, and audit an LLM-generated model for accidental strengthening.

## Schedule: 120 minutes + 45 minutes

| Minutes | Duration | Activity | Slides | Evidence of learning |
|---|---:|---|---|---|
| 00–10 | 10 | Scenario, requirements, prediction | 1–4 | State what must never happen |
| 10–16 | 6 | Read the Python and predict both schedules | 5–6 | Write down expected replies and stock |
| 16–31 | 15 | Exercise 1 in pairs | 7 | Record the forced interleaving and explain the sequential result |
| 31–40 | 9 | Compare traces and requirements | 8–11 | Identify two violated requirements and one that still holds |
| 40–45 | 5 | Exercise 2, Stage 1 inventory | 12 | Cite Python spans and give a critical-window witness |
| 45–55 | 10 | State transitions and notation | 13–14 | Read notation and the state transition |
| 55–60 | 5 | Break | — | Keep the Stage 1 inventory for the draft |
| 60–75 | 15 | Exercise 2, Stage 2 draft and peer review | 15–16 | Map source spans to actions with inventory IDs and state two assumptions |
| 75–80 | 5 | Release the reference and walk the complete model in order | 17; appendix 33–41 | Trace Init through Send, Dispatch, Check, Commit, Receive, Next/Spec and invariants |
| 80–95 | 15 | Facilitator walkthrough of the TLC counterexample | 18–21 | Match states 7–9 to the four Python events |
| 95–105 | 10 | Exercise 3 in pairs | 22 | Run the edited starter under the forced schedule and identify the model change |
| 105–110 | 5 | Compare repairs and check the fixed model | 23–25 | Compare replies, stock and TLC results |
| 110–120 | 10 | Bounds, transfer and exit exercise | 26–28 | Qualify the finite check |
| 120–165 | 45 | Questions and optional examples | 29–32; appendix 33–41 | Apply the method to participants' systems |

Exercise 2 uses 20 minutes of pair work across the break: five for inventory, eight for drafting and seven for review. At minute 75, supply the reference even if a draft has syntax errors. Slides 13–14 cover notation and the state-transition diagram. The complete model, in order, is appendix 33–41: state, Init, Send, Dispatch, Check, Commit, Receive, Next/Spec, invariants. Slide 10 is the race-window sequence.

## Pedagogical choices

**Why this bug?** Check-then-act races recur in quotas, stock allocation and admission checks. This is an approachable example of that family, not a claim that it is statistically the most common concurrency bug. The business failure is immediately visible and two clients suffice. A deadlock needs more lock-state machinery; retries and duplicate processing introduce failure assumptions before learners understand atomic actions.

**Why Python asyncio?** The await makes the vulnerable scheduling boundary visible. Single-threaded execution still permits a logical race between tasks. There is no need to teach CPU memory models or the GIL.

**Why message queues?** Explicit FIFO requests and per-client replies make channels and guards concrete. They avoid network setup and HTTP libraries. Explain that this is a server architecture inside one process.

**Why direct TLA+?** Learners see guards, primed variables and UNCHANGED directly. PlusCal is an alternative follow-up, not an extra notation to master today.

**Why a recheck repair?** The shared-state check and update can run together without an await in this single event loop. A lock is useful when the critical section must suspend, but is not needed for this exact repair. A process-local lock would not fix a multi-process database deployment.

## Preparation and materials

Projector, editor with a large font, terminal, pack extracted locally, and optionally an LLM. Prepare three terminal tabs for Python, TLC and source. Keep `evidence/` available if a live run fails. Do not give learners the reference answer until minute 75, after the draft and peer review. The starter and specification are sufficient for the extraction prompt.

## Assessment

Each pair hands in: one runnable model, one counterexample explanation, a code/action mapping, the repaired code or patch, and a two-sentence statement of what the finite check establishes and what it leaves unproved.

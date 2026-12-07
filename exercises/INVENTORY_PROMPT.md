# Inventory-generation prompt

Use this before `LLM_PROMPT.md`. It produces the shared-state, suspension-point,
atomic-span and critical-window inventory that a TLA+ model must preserve.
Attach only `SPEC.md` and `code/starter.py`; do not attach the reference branch.

Copy the following:

---

You are auditing a Python asyncio program so its concurrency behaviour can be
modelled in TLA+.

Inputs: SPEC.md and code/starter.py. Use only these files. Do not use a
reference TLA+ model, an answer key, or an external description of the bug.
Do not write TLA+ yet. Produce an inventory only.

Goal
Identify every piece of shared state, every suspension point, every atomic
span, and every guard that a faithful TLA+ model must preserve.

Scope and rules
- Inventory the implementation as written, including mistakes. Do not repair
  it, and do not add locks, transactions, rechecks, retries, or duplicate
  suppression.
- Assume one process and one asyncio event loop unless SPEC.md says otherwise.
- Synchronous code between awaits is atomic with respect to other tasks.
- An await may or may not suspend. Say "always", "sometimes", or "never", and
  give the reason. An await on an already-ready queue may not suspend.
- A shared object is any object reachable by more than one task. Classify each
  as product state, test instrumentation, or diagnostics.
- Do not treat a test-only gate, barrier, or schedule as product behaviour.
  Mark it as instrumentation and exclude it from the product inventory.
- Include `create_task`, `gather`, `wait_for`, event operations, and queue
  operations even when they are not written with `await`.
- Cite the function and line reference for every row. If a line number is not
  available, cite the function and the surrounding statement.
- Mark uncertainty explicitly. Do not guess a guard or a write.
- Do not conflate client-side control state with handler-side control state.
- Do not merge separate atomic spans because the intended repair would make
  them one span.

Output
Start with a short "Critical windows" summary, then the tables below.

1. Shared state
   Columns: ID | Object/field | Type | Initial value | Read at | Written at |
   Product / test / diagnostic | Notes

2. Channels and queues
   Columns: ID | Channel | Producer | Consumer | Ordering and capacity |
   Send site | Receive site | Suspension behaviour

3. Per-task control state
   Columns: ID | Task | State or local | Values | Set at | Read at |
   Must survive an await? | Why it matters

4. Async points
   Columns: ID | Site | Await or async operation | Suspends? |
   Shared state touched | Atomic span before | Atomic span after | Notes

   Cover every await, async for, async with, create_task, gather, wait_for,
   event wait/set, queue get/put, and sleep. Classify each as a channel receive,
   channel send, external suspension, join, or orchestration.

5. Atomic spans
   Columns: ID | Span | Code sites | Guard | Writes | Variables left unchanged |
   Candidate TLA+ action | Source-fidelity note

   An atomic span is a maximal sequence of statements with no suspension point
   between them. Include the branch condition that controls the span. Do not
   add `UNCHANGED` variables that the span actually writes.

6. Critical windows
   Columns: ID | Read site | Suspension site | Write site |
   Why the read can be stale | Concrete code-level schedule or witness

   A critical window is a read of shared state before a suspension and a write
   after it where the write relies on the earlier read. List every one, not
   only the one you think is the bug.

7. Guards and control flow
   Columns: Action or span | Guard | Branch outcome | Source site

8. Assumptions and exclusions
   List what the inventory assumes: scheduling, audit completion, failure
   model, cancellation, fairness, bounds. List what is outside the supplied
   environment.

9. Self-check
   - Every await and async operation in the file appears in table 4.
   - Every shared object in table 1 has at least one reader and one writer.
   - Every critical window in table 6 names both its read and its write.
   - Every row has a source reference.
   - No test-only gate is presented as product state.
   - No TLA+, repair, or correctness verdict is included.

Stop after the inventory. If something cannot be determined from the supplied
files, say so rather than filling it in.

---

## Stage 2

Attach the completed inventory with `SPEC.md` and `code/starter.py`, then use
`LLM_PROMPT.md` to produce the TLA+ module and configuration.

# Stage 1 · Inventory the Python concurrency

Start a fresh chat. Attach only `SPEC.md` and `code/starter.py`. Copy the prompt below and save the resulting inventory for Stage 2.

---

Read `code/starter.py` and `SPEC.md`. Produce a source-cited inventory from which a reviewer can reconstruct the interleavings of the ungated service. Use the Python code for behaviour and the spec for environment assumptions and requirements. Record a requirement as a guard only where the code tests it. Do not use a reference TLA+ model or answer key, do not write TLA+, and do not propose repairs; stop at the inventory.

Assume one process and one event loop unless `SPEC.md` says otherwise. Statements between yields are atomic with respect to other tasks. An await may complete immediately or suspend.

For each point where another task can run, answer three questions. What has this task already decided? What can another task change? What will the first task read or do when it resumes?

Return the four tables below. Give each row an ID. Cite `function:line` or the function and a short source fragment. Refer to earlier rows by ID.

### 1. State and channels

| ID | Object, field, channel, or local | Owner or sharing tasks | Initial value | Read at | Written at | Role |
|---|---|---|---|---|---|---|

Include shared state and task-local values or branch choices needed to explain later behaviour. Distinguish client, server, and handler state. For each channel, identify its endpoints, ordering, and capacity. Mark initialization-only writes. Use the Role column to classify each entry as product state, test instrumentation, diagnostics, or local decision.

### 2. Scheduling sites

| ID | Task and source site | Operation | Does the caller yield? | Condition and effect | Scope |
|---|---|---|---|---|---|

Cover every await and every operation that spawns, wakes, joins, or cancels a task, sends or receives a message, or enforces a timeout. Classify the caller on the reachable path as **always yields**, **yields if …**, or **continues**. Identify any task the operation makes runnable. Follow awaited helpers to the underlying operation and cross-reference both sites when they describe one suspension. Use the Scope column to mark product behaviour, test gates, driver schedules, and cleanup.

### 3. Atomic spans

| ID | Task and source path | Entry condition | Reads and decisions | Writes and sends | Next control point |
|---|---|---|---|---|---|

Trace each reachable product branch. Group statements that execute in the same task without yielding. At an await that can complete immediately, show the uninterrupted path and the suspended path wherever each is feasible. A helper call, branch, or loop iteration can fall inside a span.

For each entry condition, say where it was evaluated. If an earlier branch determines the continuation, record that choice. For each update, identify which values the task reads at the update itself.

### 4. Critical windows

| ID | Earlier observation or decision | Yield site | Intervening action | Later use | Feasible schedule |
|---|---|---|---|---|---|

List each distinct case where a task acts on an earlier observation that another task can invalidate while the first is suspended. Give the shortest schedule that shows the dependency, using task instances and span IDs. State what the first task carries across the suspension and what it reads afresh. Each schedule must be possible with the test gate disabled. Label a schedule reasoned from the source as a `reasoned witness`; if you ran it, label it an `executed witness` and give the command.

Finish with assumptions, exclusions, and unresolved questions. Cite scheduling assumptions, bounds, and excluded failures. Identify any fairness or eventual-completion assumptions used for progress.

Before stopping, check:
- every scheduling site maps to a product span or a named exclusion;
- every await and async operation is in the scheduling table;
- every shared object has a read and a write;
- every critical window has a witness;
- every witness is possible with the test gate disabled;
- no test gate is presented as product state.

Stop at the inventory. Leave TLA+, repairs, and correctness verdicts for later stages.

---

## Stage 2

Start a fresh chat with the completed inventory, `SPEC.md`, and `code/starter.py`. Use `STAGE2_EXTRACTION_PROMPT.md` to generate the model. Ask the extractor to check the inventory against the source, report discrepancies affecting guards, updates, or scheduling, and map each TLA+ action to its span IDs. Any split or merge that changes where tasks can interleave needs a justification.

*Copyright 2026 Scidonia Limited. Licensed under CC BY 4.0 for documentation and slides.*

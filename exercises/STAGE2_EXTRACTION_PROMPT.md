# Stage 2 · Generate the TLA+ implementation model

Start a fresh chat. Attach exactly three inputs: `SPEC.md`, `code/starter.py`, and the **completed inventory** produced with [the Stage 1 prompt](STAGE1_INVENTORY_PROMPT.md). Keep the reference model, fixed code, and example traces out of the chat. Copy the prompt below. Save the inputs, prompt, model name/version, available settings, date, and unedited response with your attempt.

---

Generate a runnable TLA+ model of the ungated service in `code/starter.py`. Use the Python for transitions, `SPEC.md` for the supported environment and properties, and the inventory as the proposed mapping between them. Preserve the implementation as written.

**Check the inventory against the source.** Keep its row IDs. Report only discrepancies or omissions that affect state, guards, scheduling, updates, or observable outcomes. For each, cite the Python statement and say what the model will encode. Identify any unresolved ambiguity and the assumption used to proceed.

**Specify the properties first.** Before the files, restate the safety requirements S1–S6 from `SPEC.md` in this table:

| ID | English requirement | TLA+ predicate or structural argument | What is counted or observed | Kind |
|---|---|---|---|---|

Use the exact meaning of `SPEC.md`; do not strengthen or weaken a requirement. The inventory supplies transitions, not requirements. Mark `TypeOK` separately as a modeling invariant, not a requirement. S6 is a structural obligation; explain which transitions enforce it. Keep P1 and fairness out of the safety configuration. If a property cannot be expressed as a state invariant, say why and give the transition argument; do not replace it with a weaker invariant. Any property not checked by TLC must be marked unverified.

**Return two complete files** in separate, labelled code blocks.

1. `Extracted.tla` — module `Extracted`, using standard TLA+ modules. Parameterize it by a finite nonempty set of client IDs and a nonnegative initial capacity. Define `Init`, `Next`, `vars`, and `Spec`. Give every action a next-state assignment or an `UNCHANGED` clause for every variable.
2. `Extracted.cfg` — a runnable TLC safety configuration with two distinct clients and capacity one. Select `SPECIFICATION Spec` and explicitly list the invariants to check.

**Build actions from the inventory.**

- Represent the FIFO request channel as a sequence and reply mailboxes as a function indexed by client. Preserve send, dispatch, handler execution, and client receipt. One request per client should follow from client control flow. Keep client and handler control distinct and stock shared across handlers.
- Place action boundaries at possible transfers of control. A ready operation may continue in the same turn. Preserve each branch decision across suspension and read mutable operands at the point where Python uses them. If a split introduces an interleaving, or a merge removes one, state the affected observation and justify the abstraction for the properties being checked.
- Model scheduling and audit resumption without wall-clock time or the forced test gate. Include only source-backed guards and updates. Leave repairs for the repair exercise.
- Define normal completion from finished work and delivered outcomes. Enable an explicit unchanged step there. Keep TLC deadlock checking enabled so a stranded request or handler remains observable.

**Check the requirements independently.** Define `TypeOK` separately as the representation and domain invariant. Define `NoOversell` (S1) and `StockNonnegative` (S2). Count successful reservations when recorded, even if a reply is still queued. Give stock an integer type that admits negative values. Define and configure checks for accounting (S3), honest replies (S4), and justified rejection (S5), including replies already consumed. For S6, explain which transitions enforce each at-most-once obligation. A set of booked IDs alone cannot reveal a repeated booking of the same ID. Keep safety predicates out of action guards, state constraints, and terminal conditions. Reserve P1 and its fairness assumptions for the optional progress exercise.

**Return a compact correspondence review** after the files:

| TLA+ action | Inventory span / scheduling IDs | Python site | Guard, reads, and updates | Scheduling abstraction |
|---|---|---|---|---|

Account for every product span and identify omitted instrumentation or diagnostics. For each critical-window ID, give the corresponding action sequence and client identities, or identify the transition that prevents it. Distinguish a source-derived schedule from a TLC trace.

Give the TLC command for running the two files from the repository root with the workshop jar. If you run TLC, report the exact command, configuration, and observed result, including the first reported violation or tool error. Otherwise mark the files **unverified**. Scope any checker result to the model and configuration actually run.

---

## Checking the generated files

Save both files in the repository root. With the setup in [SETUP.md](../SETUP.md), run:

```sh
java -cp "${TLA_JAR:-tools/tla2tools.jar}" tlc2.TLC -workers 1 -config Extracted.cfg Extracted.tla
```

- **Parser or configuration error:** Supply the exact diagnostic and request the smallest correcting diff. Review any change to a guard, update, or action boundary as a semantic change.
- **Counterexample:** Map the trace back to inventory IDs and Python statements. Identify the first violated requirement and whether each interleaving is feasible in the ungated service. Reproduce the schedule or explain the abstraction that admits it before proposing a repair.
- **No violation reported:** Check which invariants TLC actually evaluated. Replay the inventory's critical-window witnesses against the action guards and identify any step the model rules out.

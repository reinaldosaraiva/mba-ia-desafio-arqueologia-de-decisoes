# Stateless Contract

This file is the short execution contract for stateless work in this repo.

It adapts the reentry stateless-execution model to local conventions.

## Mode Detection

- **Journal 3.3:** `plans/journal.jsonl` exists. The journal is authoritative;
  `plans/INDEX.md` and `plans/CURRENT.md` are generated views and must not be
  hand-edited.
- **Legacy 2.x:** no journal exists. `INDEX.md` and `CURRENT.md` remain
  authoritative, manually maintained files.

## Non-Negotiable Rules

1. Chat history is disposable. Files in `plans/` are the durable execution memory.
2. Lifecycle authority is mode-specific: `journal.jsonl` in 3.3, `INDEX.md` in 2.x.
3. `plans/CURRENT.md` is the kickoff router for a fresh session; it is generated in 3.3 and manually maintained in 2.x.
4. Routing pointer, lifecycle status, and execution lock are separate concepts. Never collapse them.
5. Read only the files explicitly required by the active session before acting.
6. Keep work inside the scope of the active session. Do not silently spill into the next session.
7. Validate the current baseline before making changes when the session requires it.
8. Results belong in files, not only in chat. Evidence before status.
9. If an external component is required, document it explicitly under the master plan.
10. Forecast remaining work in sessions (rounds), never in days, weeks, or months.
11. The master plan declares N proposed sessions upfront. Detail S(N+1) only after S(N) closes with verdict in {GO, PASS}.
12. `PLANNED` is a narrative forecast only: no session file and, in 3.3, no journal registration. Materialized sessions use only READY, IN_PROGRESS, BLOCKED, FAILED, or COMPLETE.
13. Each session closes with a verdict separate from lifecycle status: GO, PASS, BLOCKED, or FAIL. In 3.3 the verdict is a `session-verdict` event.
14. Plan status is one of ACTIVE, BLOCKED, FAILED, or COMPLETE. Never store composite values such as `COMPLETE / PASS` in 3.3 state.
15. Overrun beyond the master plan budget requires explicit user direction in results plus a journal `note` in 3.3, or in CURRENT.md narrative in 2.x.

## Closeout Contract

Before closing a session in either mode:

1. write or refresh the results, handoff, design-contract, or state artifact
2. record the verdict (GO/PASS/BLOCKED/FAIL) at the top of the results file
3. map the verdict to canonical status: GO/PASS -> COMPLETE, BLOCKED -> BLOCKED, FAIL -> FAILED
4. author a successor file only when cascading authorship is unlocked
5. clear the lock if one was held

Then branch by mode:

- **Journal 3.3:** append `status-changed` for the session (and plan when its
  lifecycle changes), `session-verdict`, optional
  `session-sliced` (status READY), `current-changed`, and finally
  `closeout-transaction-committed`. Do not edit `INDEX.md` or `CURRENT.md`;
  validate the regenerated views and require zero reducer warnings.
- **Legacy 2.x:** update the session/master-plan status, `INDEX.md`, and
  `CURRENT.md` manually as needed. The SessionEnd scaffold hook may reconcile a
  non-materialized `PLANNED` forecast in this mode only.

If these are not done, the repo is not in a trustworthy stateless state.

## Authority Order

When sources conflict, this order wins:

1. In journal 3.3, `plans/journal.jsonl` for status, verdict, and pointer; generated `INDEX.md`/`CURRENT.md` are read-only views.
2. In legacy 2.x, `plans/INDEX.md` for status and `plans/CURRENT.md` for pointer.
3. `plans/P00X.md` for workstream context and narrative forecasts.
4. `plans/P00X-S00Y.md` for the active execution scope.
5. `plans/P00X-S00Y-results.md`, `-handoff.md`, `state_*.md` for evidence.
6. `plans/P00X-design-contract.md` and ADRs for frozen decisions.
7. Project instruction files for global rules.
8. Chat is never authoritative.

## Kickoff

For a fresh stateless session, use exactly:

```text
Continue in stateless mode from plans/CURRENT.md
```

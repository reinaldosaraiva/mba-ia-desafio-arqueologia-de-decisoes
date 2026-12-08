# Plans Index

This file is the state board for stateless execution.

**Mode boundary:** when `plans/journal.jsonl` exists (Reentry 3.3), this is a
generated view of the journal and must never be hand-edited. Without a journal
(legacy 2.x), this file is authoritative and manually maintained. Este repo está no modo 2.x.

## Quick Start

For a fresh agent session, use this exact one-line kickoff:

```text
Continue in stateless mode from plans/CURRENT.md
```

## Operating Rule

Chat history is disposable. `plans/` files are the durable execution memory.

All active sessions also obey `plans/STATELESS-CONTRACT.md`.

## Mandatory Closeout Updates

In both modes, write results with a separate verdict and create a handoff when
state remains open, blocked, or risky. Lifecycle status must be canonical:
plans use ACTIVE/BLOCKED/FAILED/COMPLETE; materialized sessions use
READY/IN_PROGRESS/BLOCKED/FAILED/COMPLETE.

- **Journal 3.3:** append `status-changed` for the session and plan as needed,
  `session-verdict`, optional
  `session-sliced`, `current-changed`, and `closeout-transaction-committed`.
  Reentry regenerates this file and `CURRENT.md`; do not edit either view.
- **Legacy 2.x:** update the session/master-plan row, this file, and
  `CURRENT.md` manually as needed.

## Status Precedence

If a historical session artifact conflicts with the current project state:

1. In journal 3.3, `plans/journal.jsonl` wins and this generated view must be regenerated.
2. In legacy 2.x, this file wins for plan/session status and `CURRENT.md` wins for the pointer.
3. The parent `P00X.md` is authoritative for context and narrative forecasts.
4. The design contract is authoritative for frozen specs; results preserve evidence and verdicts.

## Lock Source

- Machine-readable locks: `plans/LOCKS.json`

## Verdict Vocabulary

Each session results file records exactly one terminal verdict:

| Verdict | Meaning | Unlocks next session detailing |
|---------|---------|-------------------------------|
| `GO` | Strategic checkpoint passed; design or scope is approved | yes |
| `PASS` | Execution checkpoint passed; deliverables met success criteria | yes |
| `BLOCKED` | Cannot proceed; handoff file required, next session frozen | no |
| `FAIL` | Terminal failure; redesign required, may spawn rollback session | no |

`GO` is used for design/decision rounds (S001 typically). `PASS` is used for delivery rounds. `BLOCKED` and `FAIL` halt cascading authorship.

Verdict is separate from lifecycle status. Never use a composite status such as `COMPLETE / PASS`.

## Plan Board

| Plan | Status | Goal | Current Executable Session | Authoritative Files |
|------|--------|------|----------------------------|---------------------|
| P001 | ACTIVE | Reconstruir, sem inventar, as ADRs da Horalis (2019 a 2025) e o retrato do sistema de hoje | `P001-S007` | `plans/P001.md`, `plans/P001-S007.md` |

## P001 Session Index

| Session | Status | Purpose | Authoritative Files |
|---------|--------|---------|---------------------|
| P001-S001 | COMPLETE | Censo de candidatos com âncoras e contrato de desenho congelado | `plans/P001.md`, `plans/P001-S001.md`, `plans/P001-S001-results.md` |
| P001-S002 | COMPLETE | Linha do tempo provada pelo git e pelo código | `plans/P001.md`, `plans/P001-S002.md`, `plans/P001-S002-results.md` |
| P001-S003 | COMPLETE | O porquê a partir dos rastros: motivos, divergências e Needs Input | `plans/P001.md`, `plans/P001-S003.md`, `plans/P001-S003-results.md` |
| P001-S004 | COMPLETE | ADRs em formato MADR com relações e checagem das evidências | `plans/P001.md`, `plans/P001-S004.md`, `plans/P001-S004-results.md` |
| P001-S005 | COMPLETE | Índice das ADRs: linha do tempo, grafo Mermaid e descartados | `plans/P001.md`, `plans/P001-S005.md`, `plans/P001-S005-results.md` |
| P001-S006 | COMPLETE | HLD e C4 do HEAD, com os diagramas compilando | `plans/P001.md`, `plans/P001-S006.md`, `plans/P001-S006-results.md` |
| P001-S007 | READY | README do processo, revisão final e entrega na main do fork | `plans/P001.md`, `plans/P001-S007.md` |

`PLANNED` rows are allowed only as non-materialized narrative forecasts in the
master plan. Legacy 2.x may keep a `PLANNED` row here while no session file exists.

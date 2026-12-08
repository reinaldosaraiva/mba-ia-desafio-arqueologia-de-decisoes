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

## Status Precedence

If a historical session artifact conflicts with the current project state:

1. In legacy 2.x, this file wins for plan/session status and `CURRENT.md` wins for the pointer.
2. The design contract is authoritative for frozen specs; results preserve evidence and verdicts.

## Lock Source

- Machine-readable locks: `plans/LOCKS.json`

## Plan Board

| Plan | Status | Goal | Current Executable Session | Authoritative Files |
|------|--------|------|----------------------------|---------------------|
| P001 | COMPLETE | Reconstruir, sem inventar, as ADRs da Horalis (2019 a 2025) e o retrato do sistema de hoje | none | `plans/archive/P001.md`, `plans/archive/INDEX-P001.md` |

## P001 (arquivado em 2026-12-08)

Plano concluído: sete sessões fechadas (S001 com GO, S002 a S007 com PASS). A entrega está publicada na `main` do fork, commit `1f930a6`, sobre o base `683762f`. O índice das sessões arquivadas, com status e veredito de cada uma, está em `plans/archive/INDEX-P001.md`. O quadro das sessões saiu daqui porque o checador exige que sessão COMPLETE tenha resultado na raiz de `plans/`; os resultados foram para o arquivo.

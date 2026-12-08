# Current Kickoff

This file is the stable single-line kickoff entry point for a fresh stateless session.

**Mode boundary:** in journal 3.3 this file is generated from
`plans/journal.jsonl` and must not be hand-edited. In legacy 2.x it is the
manually maintained authoritative routing pointer. Este repo está no modo 2.x.

## Use This Exact Kickoff

```text
Continue in stateless mode from plans/CURRENT.md
```

## Current Plan Pointer

- Current master plan: `plans/P001.md`
- Current executable session: `P001-S007`

## Current Session Baseline

For a fresh stateless session:

1. read `plans/INDEX.md`
2. read `plans/STATELESS-CONTRACT.md`
3. read `plans/LOCKS.json`
4. read as regras globais do dono (o repo não tem arquivo de instruções próprio)
5. read `plans/P001.md`
6. read `plans/P001-design-contract.md` (only sections relevant to the active session)
7. read the predecessor results file, `plans/P001-S006-results.md`
8. read the current executable session plan
9. stop after reconstructing context unless the user explicitly asked to execute the session

## Durable Narrative Location

Em modo 2.x, este arquivo pode guardar notas curtas, que não substituem o quadro de estado.

- Branch de trabalho: `reentry/P001` (guarda `plans/`). A `main` recebe só os commits das entregas.
- Fork de entrega: `reinaldosaraiva/mba-ia-desafio-arqueologia-de-decisoes` (remote `fork`). O remote `origin` continua no repo base.
- Diretiva congelada do dono: `plans/state_enunciado.md`. Registro do processo: `plans/state_processo.md`.
- S001 (GO, `669773f`), S002 (PASS, `107dfff`) e S003 (PASS) fechadas em 2026-12-08. Censo, linha do tempo, porquê e lista final de 16 ADRs: `plans/state_decisoes.md` (a lista é a seção 2B).
- S004, S005 e S006 (PASS) fecharam: ADRs, índice, HLD e C4 estão em `docs/`, só na branch de trabalho; a `main` ainda não tem nada. O push para a `main` depende de autorização do dono ("si", 2026-12-08, vale até antes do push).
- O Jev esgotou a cota do trecho de S001 a S003.
- Commits por sessão são feitos pelo agente sem parada (autorização do dono em 2026-12-08). Paradas previstas: no fim da S003, antes da escrita das ADRs, e antes de qualquer push para a `main`.
- Estado do trabalho em cada sessão: `plans/state_decisoes.md`. Checagem mecânica de hashes e caminhos: `python3 plans/tools/checar_evidencias.py <arquivo>`.

## Closeout Rule

In journal 3.3, append `current-changed`; Reentry regenerates this file, and the
closeout ends with `closeout-transaction-committed`. In legacy 2.x, update this
file manually before closing the previous session.

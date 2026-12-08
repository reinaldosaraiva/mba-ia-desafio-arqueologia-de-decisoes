# P001 Design Contract

Este arquivo congela as invariantes da especificação de `P001 - Arqueologia de Decisões da Horalis`. Depois de congelado pela `P001-S001`, as sessões seguintes precisam implementá-las exatamente. Qualquer desvio exige emenda documentada, com a direção explícita do dono preservada nos resultados e no relato de `plans/CURRENT.md` (modo 2.x).

**Frozen by:** `P001-S001` on 2026-12-08 (rascunho do `/master` na mesma data; §17 conferido contra o enunciado congelado e contra os sete rastros)
**Authority:** Este arquivo prevalece sobre decisões ad hoc dos planos de sessão, a menos que o resultado da sessão documente uma emenda aprovada.

---

## 1. File Naming

| Artifact | Pattern | Example |
|----------|---------|---------|
| Master plan | `plans/P\d{3}\.md` | `plans/archive/P001.md` |
| Session plan | `plans/P\d{3}-S\d{3}\.md` | `plans/archive/P001-S001.md` |
| Session results | `plans/P\d{3}-S\d{3}-results\.md` | `plans/archive/P001-S001-results.md` |
| Session handoff | `plans/P\d{3}-S\d{3}-handoff\.md` | `plans/archive/P001-S001-handoff.md` |
| Design contract | `plans/P\d{3}-design-contract\.md` | `plans/archive/P001-design-contract.md` |
| State snapshot | `plans/state_<name>\.md` | `plans/state_decisoes.md` |

**Rules:**

- Plan and session numbers are zero-padded to 3 digits.
- Session numbers are unique within a plan; never reuse a number even after BLOCKED/FAIL.
- `PLANNED` means narrative forecast only and its session file does not exist.
- State snapshots deste plano: `state_enunciado.md` (diretiva congelada), `state_historico_git.md` (histórico exportado), `state_decisoes.md` (censo e mapa de evidências), `state_processo.md` (registro do processo). Os dois com `prompt_` e `resposta_` no nome guardam despachos feitos.
- As entregas do desafio seguem o padrão do enunciado: `docs/adrs/ADR-NNN-titulo-em-kebab-case.md`, `docs/adrs/README.md`, `docs/HLD.md` e `docs/c4/horalis-c1.puml`, `horalis-c2.puml`, `horalis-c3.puml`.

## 2. Story Status Enum (extension)

No extension; plans use {ACTIVE, BLOCKED, FAILED, COMPLETE}; materialized sessions use {READY, IN_PROGRESS, BLOCKED, FAILED, COMPLETE}; PLANNED is forecast-only.

## 3. Verdict Enum

```python
class Verdict(str, Enum):
    GO = "GO"          # design/decision round approved; unlocks next
    PASS = "PASS"      # delivery round met success criteria; unlocks next
    BLOCKED = "BLOCKED"  # cannot proceed; handoff required; freezes cascading
    FAIL = "FAIL"      # terminal failure; redesign required; freezes cascading
```

**Semantics:**

- `GO` é para a sessão cuja entrega é uma decisão, um desenho ou um congelamento (S001).
- `PASS` é para a sessão cuja entrega é execução contra a especificação congelada.
- `BLOCKED` e `FAIL` param a autoria em cascata.
- O veredito vai nas primeiras 5 linhas de cada `*-results.md`, como `**Verdict:** <VALOR>`.
- Sessão não fica COMPLETE sem veredito em {GO, PASS}.
- Veredito nunca aparece dentro de um status de ciclo de vida composto.

## 4. MasterPlan Schema

Consumes the existing schema.

## 5. Cascading Authorship Rule

`P001-S00(N+1).md` só é criada depois que `P001-S00N` fecha com veredito em {GO, PASS}. Até lá é previsão narrativa `PLANNED`, sem arquivo. Em modo 2.x a previsão pode ficar `PLANNED` em `P001.md` e em `INDEX.md` até esse portão passar.

### 5.1 Interface Ledger (Consumes/Provides)

| Session | Consumes | Provides |
|---------|----------|----------|
| S001 | `contexto/LEIA-ME.md` — `tratem este material como **fonte**, não como verdade absoluta`; `docs/ARQUITETURA.md` — `O isolamento por schema existe por causa da LGPD.`; `docs/postmortems/2022-04-12-deploy-travado.md` — `Avaliar o modelo de multi-tenancy (responsável: Rafael)`; `contexto/atas/2019-04-02-kickoff-tecnico.md`; `contexto/atas/2022-05-20-reuniao-tenancy.md`; `contexto/emails/2022-05-03-dpo-criptografia.md`; `contexto/slack/arquitetura.md`; `contexto/slack/geral.md`; `plans/state_enunciado.md` — `# Arqueologia de Decisões: Reconstruindo o Porquê de um Legado com IA` | this contract (frozen); `plans/state_enunciado.md`; `plans/state_historico_git.md`; `plans/state_decisoes.md` (censo de candidatos com âncoras); `plans/archive/P001-S001-results.md` |
| S002 | S001: `plans/state_decisoes.md`; `plans/state_historico_git.md`; histórico do git e código, só leitura | `plans/state_decisoes.md` com a linha do tempo provada de cada candidato: primeiro registro, último commit, hashes, caminhos e ciclo de vida |
| S003 | S002: `plans/state_decisoes.md`; `contexto/LEIA-ME.md`; `contexto/atas/2019-04-02-kickoff-tecnico.md`; `contexto/atas/2022-05-20-reuniao-tenancy.md`; `contexto/emails/2022-05-03-dpo-criptografia.md`; `contexto/slack/arquitetura.md`; `contexto/slack/geral.md`; `docs/ARQUITETURA.md`; `docs/postmortems/2022-04-12-deploy-travado.md` | `plans/state_decisoes.md` com motivo citado, divergências, Needs Input e a lista final de ADRs e de descartados |
| S004 | S003: `plans/state_decisoes.md`; `plans/state_enunciado.md`; `plans/tools/verificar_entrega.sh` | `docs/adrs/ADR-NNN-*.md` (de 8 a 16 ADRs); `plans/tools/verificar_entrega.sh` |
| S005 | S004: `docs/adrs/` (ADRs entregues); `plans/state_enunciado.md` | `docs/adrs/README.md` |
| S006 | S004: `docs/adrs/` (ADRs para linkar no HLD); código no HEAD: `routes/web.php`; `routes/api.php`; `routes/console.php`; `config/database.php`; `config/queue.php`; `config/session.php`; `config/filesystems.php`; `docker/Dockerfile` | `docs/HLD.md`; `docs/c4/horalis-c1.puml`; `docs/c4/horalis-c2.puml`; `docs/c4/horalis-c3.puml` |
| S007 | S005: `docs/adrs/README.md` (planned S005); S006: `docs/HLD.md` (planned S006) e `docs/c4/horalis-c1.puml` (planned S006); `plans/state_processo.md` | `README.md` da raiz reescrito; verificação final registrada; entrega na `main` do fork |

**Grounding rule:** toda âncora congelada aqui foi lida no arquivo real em 2026-12-08. Na autoria em cascata, a linha da sucessora é atualizada antes do slice: cada âncora é conferida de novo e cada marca `(planned S0NN)` cujo artefato já entregue é resolvida.

## 6. Kickoff Prompt

The single canonical kickoff sentence is exactly:

```text
Continue in stateless mode from plans/CURRENT.md
```

## 7. Authority Order (recap from STATELESS-CONTRACT)

1. Modo 2.x (sem journal): `plans/INDEX.md` para status e `plans/CURRENT.md` para o ponteiro.
2. `plans/archive/P001.md` para o contexto do workstream e as previsões narrativas.
3. `plans/archive/P001-S00Y.md` para o escopo de execução ativa.
4. Results, handoff e artefatos de estado como evidência.
5. Este contrato de desenho como especificação congelada.
6. Arquivos de instrução do projeto para regras globais.
7. O chat nunca é autoritativo.

## 8. Council Verdict Output Contract

Human-only verdict assignment for this workstream: não há conselho. O harness selecionado registra o veredito a partir das evidências, e o dono aprova nos portões de desenho e de plano.

## 9. Schema Migrations (if any)

Nenhuma.

## 10. Skill Layouts (if any)

Nenhuma.

## 11. Skill Outputs (if any)

Nenhuma.

## 12. Skill Inputs (if any)

Nenhuma.

## 13. Consistency Checker

Este workstream usa o checker global `~/.claude/skills/reentry/scripts/check_plans_consistency.sh .` (o repo não tem cópia local) e não adiciona extensões a ele. Além do checker, cada entrega tem checagem mecânica própria por comandos git e pelo script `plans/tools/verificar_entrega.sh` (criado na S004 e ampliado na S006 e na S007), que fica fora da `main`.

## 14. Legacy Migration (if any)

Nenhuma.

## 15. Out of Scope

1. Alterar código, configuração, testes ou rastros, inclusive corrigir bugs ou "consertar" fonte que pareça errada. Problema encontrado vai para a seção de riscos do HLD ou para a própria ADR.
2. PRD, RFC, FDD, LLD, C4 nível 4, engineering guidelines e qualquer mecanismo para manter a documentação atualizada automaticamente.
3. O funcionamento interno do app do paciente, que só existe aqui como cliente da API.
4. Rodar a aplicação. É opcional no enunciado, e a regra do dono proíbe Docker no MacBook; só acontece em host do laboratório e só se a leitura do código deixar dúvida.
5. Publicar `plans/` na `main`: a árvore de plano fica só na branch `reentry/P001`.
6. Plugins do curso (`claude-mkt-place`). Não são fonte nem requisito. Se forem usados como referência de prompt, a saída deles é rascunho a conferir: o gerador de ADRs traduz os status e o Needs Input, usa outro formato de data e não cita commits; o gerador de C4 parte de um FDD que este repo não tem.
7. Registrar decisão nova ou opinião sobre decisão antiga. As ADRs registram o que foi decidido e por quê.

## 16. Amendment Process

Once frozen, this contract is immutable for the duration of P001 unless:

1. The user explicitly directs an amendment, recorded in results plus a journal `note` in 3.3, or in `plans/CURRENT.md` narrative in 2.x
2. A session results file documents the amendment, the session that proposed it, and what changed
3. This file is updated with an `## Amendments` section appended below

No silent edits.

## 17. Invariantes congeladas e portões

Regras que toda sessão precisa obedecer. A S001 as valida contra as fontes antes de congelar.

- **R1 Unidade.** Cada ADR registra exatamente uma decisão. Duas decisões não entram numa ADR, e uma decisão não é repartida em duas.
- **R2 Data.** A data da ADR é a de um commit ou de um rastro citado na própria ADR, dentro da janela que vai do primeiro registro da decisão nas fontes ao último commit que a implementa.
- **R3 Evidência.** Toda ADR cita pelo menos um hash que existe no fork (`git cat-file -e <hash>` sem erro) e um caminho que existe no HEAD ou em algum commit da `main` (`git log main --oneline -- <caminho>` não vazio).
- **R4 Porquê.** Motivo, alternativas e consequências vêm só das fontes, com citação literal (arquivo e linha). O que a fonte não responde vira Needs Input, dizendo o que falta saber.
- **R5 Divergência.** Quando as fontes discordam sobre o motivo, a ADR registra a divergência, diz qual fonte adotou e por quê.
- **R6 Relações.** Substituição e emenda aparecem nas duas ADRs do par, com link, e a ADR substituída fica com status Superseded.
- **R7 Estado atual.** HLD e C4 descrevem o HEAD `683762f`, conferido no código. Nada do que deixou de existir aparece como atual, e nenhum container atual fica de fora.
- **R8 Superfície.** A `main` só difere do base em `docs/adrs/`, `docs/HLD.md`, `docs/c4/` e `README.md`, e o histórico do base fica intacto.
- **R9 Papel da IA.** Nenhum modelo afirma fato. O quê e quando vêm do git. Modelo só propõe, e toda proposta é conferida contra a fonte antes de entrar.
- **R10 Forma.** Português correto; status e marcações em inglês como no curso (`Proposed`, `Accepted`, `Rejected`, `Deprecated`, `Superseded`, `Needs Input`); datas em `AAAA-MM-DD`; sem emojis.

Os portões de aceitação do plano são os da seção "Acceptance Gates" de `plans/archive/P001.md`.

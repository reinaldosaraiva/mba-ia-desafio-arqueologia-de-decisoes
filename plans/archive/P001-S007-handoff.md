# P001-S007 Handoff

> Handoff pedido pelo dono em 2026-12-08, antes de limpar o contexto. A sessão ativa é a `P001-S007`, que ainda não começou. Este arquivo é evidência e contexto, nunca autoridade de ciclo de vida: o estado manda em `plans/INDEX.md` (modo 2.x) e o ponteiro em `plans/CURRENT.md`.

## Evidence Inventory (complete before narrative)

| Category | Source and scope checked | Finding and resolution / next evidence |
|----------|--------------------------|----------------------------------------|
| Failures and open issues | `bash plans/tools/verificar_entrega.sh tudo` e `bash ~/.claude/skills/reentry/scripts/check_plans_consistency.sh .` em 2026-12-08 | 0 falha nos dois, no commit `49cd75c`. |
| Failures and open issues | `git status --short` | Árvore limpa; branch `reentry/P001` na mesma revisão do `fork/reentry/P001`. |
| Unknown, unverified, or pending | Pergunta aberta ao dono | Perguntei "Y = executa tudo inclusive o push para a `main`; P = executa e para antes do push". A primeira resposta foi "handoff"; depois, em 2026-12-08, o dono respondeu **"Y"**: há autorização para executar a S007 inteira, inclusive o push. |
| Unknown, unverified, or pending | Diagramas C4 (render em `/tmp/c4out`, apagado na próxima limpeza) | Compilam e renderizam sem erro, mas ninguém viu as imagens: o modelo da sessão não lê imagem. Quem puder deve olhar. |
| Unknown, unverified, or pending | Mermaid de `docs/adrs/README.md` | Sintaxe básica conferida e 17 setas iguais aos 17 pares dos metadados; não foi visto renderizado no GitHub. |
| Unknown, unverified, or pending | `mas-validate` sobre ADRs | PASS sem P0 veio do texto anterior às 8 correções de P2; não foi repetido. A S007 roda sobre a entrega inteira. |
| Counterevidence or contradiction | ADR-014 (motivo da unificação do banco) | Ata de 2022 contra Slack de 2023; fonte adotada: a ata, com três motivos na ADR. Resolvido no texto; permanece como divergência registrada. |
| Context loss or unavailable sources | Jev | Uma chamada feita (J1), cota do trecho consumida. Não está claro se autorizações novas abrem rodada nova: **não chamar o Jev sem o dono pedir**. |
| Context loss or unavailable sources | Infraestrutura de produção | Não está no repositório; o HLD usa o postmortem de 2022 e diz isso. |

## Current Reality

- Repo: fork `reinaldosaraiva/mba-ia-desafio-arqueologia-de-decisoes` (remote `fork`); `origin` é o base `devfullcycle`. Base = `683762f`.
- Trabalho na branch `reentry/P001`, publicada no fork. S001 a S006 fecharam (GO, PASS ×5). `P001-S007` está READY, com plano escrito e nada executado.
- A `main` local e a do fork são idênticas ao base: **a entrega não está na `main`**.
- Entregas já prontas e verificadas, só na branch de trabalho:
  - `docs/adrs/ADR-001` a `ADR-016` (commit `7d20fb3`);
  - `docs/adrs/README.md` (commit `f7f01b8`);
  - `docs/HLD.md` e `docs/c4/horalis-c1.puml`, `horalis-c2.puml`, `horalis-c3.puml` (commit `e4f8042`).
- `README.md` da raiz ainda é o enunciado.

## What The Session Produced

A S007 não produziu nada ainda. O que as sessões anteriores deixaram para ela usar:

1. Registro completo do processo: `plans/state_processo.md` (ferramentas, linha do tempo, despachos com tokens e custo, Jev, prompts e 13 erros da IA pegos, cada um com evidência e correção).
2. Prompts enviados, verbatim: `plans/state_prompt_verificador_cego.md` (P1) e `plans/state_prompt_passe_subq.md` (P2), com as respostas em `plans/state_resposta_verificador_cego.md` e `plans/state_resposta_passe_subq.md`.
3. Enunciado congelado, com a seção que define o README: `plans/state_enunciado.md`.
4. Ferramentas de checagem: `plans/tools/checar_evidencias.py` (hashes, caminhos e citações literais) e `plans/tools/verificar_entrega.py` com o invólucro `plans/tools/verificar_entrega.sh` (modos `adrs`, `indice`, `hld`, `c4`, `tudo`), mais `plans/tools/janelas.tsv`.
5. PlantUML oficial: `~/.cache/mas/plantuml/plantuml-1.2026.10.jar`, fora do repositório (o verificador acha sozinho; ou defina `PLANTUML_JAR`).

## Roteamento de execução (tiered-first)

| Tarefa | Motor escolhido | Justificativa (obrigatória se não-tiered) |
|--------|-----------------|-------------------------------------------|
| Escrever o `README.md` do processo | harness (pi + glm-5.4) | O relato é em primeira pessoa do dono e sai do registro do processo; um modelo externo só acrescentaria risco de inventar. |
| Validação cruzada da entrega inteira | `mas-validate --validator subq --writer zai` | Provider distinto do escritor; aceita até 2 MB de diff. |
| Revisão estruturada | skill `mas-review` no harness | Gate e aterramento são sempre do harness. |
| Checagens mecânicas (restrições, links, PlantUML) | scripts locais e git | Determinístico. |
| Montagem da `main` e push | harness (git) | Decisão e gate são do harness; o push depende de autorização. |

## Delegação (modelo)

| Passo | Modelo | Papel | Tokens aprox. | Correções de grounding |
|-------|--------|-------|---------------|------------------------|
| Verificador cego do roadmap (D1) | subq-savant-1.4 | rederiva o escopo só com a diretiva | 8.259 | 0 de fato; 3 lacunas de escopo incorporadas |
| Passe independente de decisões (D2) | subq-savant-1.4 | lista decisões só com as fontes | 65.494 | **3** |
| Validação cruzada das ADRs (D3) | subq-savant-1.4 | validador read-only | 32.253 | **8** (todos os P2, corrigidos) |
| Consulta sobre a divergência (J1) | jev-1.13.0 | parecer consultivo | 1.216 de entrada | 0 |

**Total correções de grounding nesta rodada:** 11. Custo do SubQ: US$ 0,0333 em três chamadas.

## Why Work Is Still Open

A S007 é a última sessão e não começou. Ela reescreve o `README.md` da raiz, roda a revisão final, monta a `main` com só as quatro superfícies permitidas e publica no fork. Falta a decisão do dono sobre até onde ir:

- **Y**: executar tudo, inclusive o push para a `main` do fork.
- **P**: executar o README e a revisão, e parar de novo antes do push.

O dono respondeu **Y** em 2026-12-08: a S007 roda inteira, inclusive o push para a `main` do fork.

## Unblock Conditions

1. O dono respondeu Y (2026-12-08). Atendido.
2. `git rev-parse --abbrev-ref HEAD` responde `reentry/P001` e `git status --short` é vazio.
3. `bash plans/tools/verificar_entrega.sh tudo` e o checador de consistência terminam com código 0.
4. `git merge-base --is-ancestor 683762f fork/main` termina com código 0, depois de `git fetch fork`.

## Safe Resume Order

1. Detectar o modo: `plans/journal.jsonl` não existe, é o modo 2.x; `plans/INDEX.md` manda no status e `plans/CURRENT.md` no ponteiro (deve apontar para `P001-S007`).
2. Ler `plans/archive/P001-S007.md` e conferir a linha de base nos três itens acima.
3. Rodar `bash plans/tools/verificar_entrega.sh tudo` e esperar "falhas: 0".
4. Só então perguntar Y ou P, se a resposta ainda não tiver chegado, e seguir o plano da S007.

## Files To Read On Resume

1. `plans/CURRENT.md` e `plans/INDEX.md`
2. `plans/archive/P001.md` (os portões de aceite estão no fim)
3. este handoff
4. `plans/archive/P001-S007.md`
5. `plans/archive/P001-S006-results.md`
6. `plans/state_processo.md` (fonte do README do processo)
7. `plans/state_prompt_verificador_cego.md` e `plans/state_prompt_passe_subq.md` (prompts verbatim)
8. `plans/state_enunciado.md` (seção "README" e "Restrições")

## Successor Session

- Successor: nenhum. A `P001-S007` é a última sessão prevista do plano.
- Authoring trigger: a S007 já está materializada (READY), porque a S006 fechou com PASS.
- Journal 3.3 registration: not applicable (legacy 2.x).
- State ownership: este handoff é só superfície; não muda o quadro nem o ponteiro.

## Notas para quem executar a S007

1. **README do processo.** Requisitos do enunciado: ferramentas e papel de cada uma; ordem da investigação; pelo menos 2 prompts em blocos de código, iguais aos guardados em `plans/`; pelo menos 2 erros da IA com a evidência e a correção; onde está cada parte e a ordem de leitura; link para o enunciado original. O P1 traz o enunciado inteiro: copie verbatim o trecho da instrução e do inventário e diga que a diretiva é o enunciado, com o link.
2. **Erros registrados** em `plans/state_processo.md`: os itens 3, 4 e 5 são do SubQ (rótulo de alternativa, motivo trocado, commit ignorado); os itens 1, 2, 6 a 13 são meus. Todos têm evidência e correção.
3. **Revisão final.** `mas-validate --validator subq --writer zai` sobre a entrega inteira; `gitleaks` antes de cada commit; dispor cada achado nos resultados.
4. **Montagem da `main`.** Na `main` local, cherry-pick de `7d20fb3`, `f7f01b8`, `e4f8042` e do commit do README. Conferir: `git merge-base --is-ancestor 683762f main` com código 0; `git diff --stat 683762f main -- . ':!docs/adrs' ':!docs/HLD.md' ':!docs/c4' ':!README.md'` vazio; `git diff --stat main reentry/P001 -- docs/adrs docs/HLD.md docs/c4 README.md` vazio. Só então `git push fork main`.
5. **Fechamento.** `plans/archive/P001.md` passa a COMPLETE e as sessões fechadas vão para `plans/archive/`, pela regra do plano.
6. **Riscos que continuam abertos e devem aparecer no README ou no fechamento:** a busca com Scout e Meilisearch ficou fora por "não estável" (se o avaliador a contar como decisão, perde-se 1 de cobertura); as datas de ADR-010 e ADR-015 são as mais frágeis; diagramas e Mermaid não foram vistos renderizados.
7. **Regras do dono que valem para o chat e para os commits:** resposta curta, sem emoji, português com acento; Commits Convencionais com o trailer `Assisted-by: zai/glm-5.4`; nunca rodar Docker nem banco no MacBook; não fazer amend nem force push; ler a saída completa das checagens antes de commitar e parar o roteiro no primeiro erro.

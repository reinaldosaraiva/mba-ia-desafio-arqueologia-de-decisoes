# P001 — Registro do processo

Registro cronológico de como a IA foi conduzida neste trabalho. É a fonte do `README.md` da raiz (o "README do processo"). Só entra aqui o que aconteceu de fato e foi conferido.

## Ambiente

- Data de início: 2026-12-08.
- Harness (coordenador e único escritor): pi (`PI_CODING_AGENT`), modelo `glm-5.4` pelo provider `zai`, raciocínio `max`.
- Repo base: `devfullcycle/mba-ia-desafio-arqueologia-de-decisoes`, último commit `683762f`.
- Fork de entrega: `reinaldosaraiva/mba-ia-desafio-arqueologia-de-decisoes` (remote `fork`).
- Branch de trabalho: `reentry/P001` (guarda `plans/`); a `main` recebe só as entregas.

## Ferramentas e papel de cada uma

| Ferramenta | Papel |
|---|---|
| pi + glm-5.4 (zai) | Condutor: decide o que investigar, escreve os prompts, confere cada afirmação contra as fontes e escreve as entregas. |
| Skills do MAS (`decide`, `master`, `reentry`) | Estrutura do trabalho: complexidade, plano em sessões, estado em arquivos. |
| `ask subq` (SubQ Savant 1.4, read-only, medido) | Segunda leitura, de outro provider: verificador cego do plano, passe independente de candidatos, validador da entrega. |
| `mas-validate` | Revisão cruzada da entrega por outro provider. |
| Jev (`mas-harness` do release `jev-77bd4bed8402`) | Consulta consultativa, no máximo uma por rodada, só em caso material não resolvido. |
| git | Fonte dos fatos (o quê mudou e quando). Nenhum modelo é usado nessa camada. |
| PlantUML (`-checkonly`) | Compilação dos diagramas C4. |

## Linha do tempo

### Iteração 1 — 2026-12-08 — pré-voo, /decide, fork e /master

1. Pré-voo, só leitura: README do repo, `ls`, regras globais, `git status` e `git log`.
2. Levantamento do ambiente: 163 commits, sendo 161 de 2019-04-01 a 2025-11-18 (seis pessoas do time) e 2 de 2026 (a exportação do contexto e o enunciado). Sete rastros com 700 linhas no total, mais o `contexto/LEIA-ME.md`.
3. `/decide` local: SCORE 6, COMPLEX, esforço max, previsão de 5 a 8 sessões. Jev: `skipped (on-demand)`. `mas-recall`: indisponível (exit 1, repo sem índice).
4. Resolução dos aliases com `ask <alias> "ok" --dry-run` (sem despacho):

   | Alias | Resolve para |
   |---|---|
   | `subq` | `subq::subq-savant-1.4` (read-only) |
   | `glm`, `zai` | `zai::glm-5.4` (mesmo modelo do harness; não serve para validar) |
   | `qwen` | `magalu::qwen38-27b-sec` |
   | `pi` | `pi::magalu-sec/qwen38-27b-sec` (full-trust) |
   | `qwen4-max` | `alibaba::qwen4-max` |
   | `deepseek-alibaba` | `alibaba::deepseek-v4-pro` |
   | `etipi` | `etipi::anthropic.claude-opus-5-5` |

5. Aprovação do dono: desenho da opção A (fatos por git, motivo por rastro, IA só propõe), `plans/` em branch de trabalho e fork autorizado.
6. Fork criado com `gh api -X POST repos/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/forks`; remote `fork` adicionado; `origin` continua no base. Branch `reentry/P001` criada a partir de `683762f`.
7. `/master`: templates do MAS lidos; inventário mecânico de 25 paths (`git ls-files | awk -F/ '{print (NF==1) ? $0 : $1"/"}' | grep -v '^plans/' | sort -u`). O repo não tem `docs/rules/lessons-learned.md`, por isso nenhuma lição foi injetada.

## Despachos para modelos

| # | Início | Alias → provider::modelo | Para quê | Resultado | Tokens | Custo em US$ (reportado pelo launcher) |
|---|---|---|---|---|---|---|
| D1 | 2026-12-08 11:07:27 | `subq` → `subq::subq-savant-1.4` | Verificador cego do roadmap (prompt P1) | SUCCESS em 31 s | 8.259 | 0,00216 |

## Prompts

### P1 — Verificador cego do roadmap

Texto exato enviado em `plans/state_prompt_verificador_cego.md`; resposta integral em `plans/state_resposta_verificador_cego.md`.

Adaptei o modelo do `/master` (etapa 4c) em dois pontos: (1) a diretiva entrou com a primeira linha da mensagem do dono e o enunciado completo, copiado de `README.md` no commit `683762f`; (2) incluí, logo depois do enunciado, as duas mensagens seguintes do dono na mesma conversa. O inventário de paths é o resultado do comando do item 7, sem curadoria.

## Erros da IA que eu peguei

Nenhum registrado até aqui. Cada erro entra com a evidência que o denunciou e a correção feita.
